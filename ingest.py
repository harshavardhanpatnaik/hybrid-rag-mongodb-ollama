import json
import os
import re
from dotenv import load_dotenv
from pymongo import MongoClient
from langchain_community.document_loaders import PyPDFLoader
from langchain_mongodb import MongoDBAtlasVectorSearch
from langchain_ollama import ChatOllama, OllamaEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

load_dotenv()

# --- 1. Config & Clients ---
MONGO_URL = os.environ["MONGO_URL"]
KAGGLE_URL = os.environ["KAGGLE_URL"]

client = MongoClient(MONGO_URL)
collection = client["rag_db"]["docs"]

embeddings = OllamaEmbeddings(
    model="nomic-embed-text:latest",
    base_url="http://127.0.0.1:11434",
)

llm = ChatOllama(
    model="muse-glimmer-30b:latest",
    base_url=KAGGLE_URL,
    temperature=0.3,
    client_kwargs={"timeout": 60},
)

# --- 2. Load & Filter PDF ---
loader = PyPDFLoader("mongodb.pdf")
docs = loader.load()
cleaned_pages = [p for p in docs if len(p.page_content.split()) > 20]

# --- 3. Tag Metadata with LLM ---
print(f"Total cleaned pages to tag: {len(cleaned_pages)}")

for idx, doc in enumerate(cleaned_pages, start=1):
    print(f"[{idx}/{len(cleaned_pages)}] Tagging page...", end=" ", flush=True)
    prompt = f"""Extract metadata from the text below and reply ONLY with valid JSON (no extra text):
{{"title": "short 3-6 word heading", "keywords": ["k1", "k2", "k3"], "hasCode": true}}

Text:
{doc.page_content[:1500]}"""

    try:
        resp = llm.invoke(prompt).content
        m = re.search(r"\{.*\}", resp, re.S)
        if m:
            data = json.loads(m.group(0))
            doc.metadata.update(data)
            print(f"OK -> {data.get('title', '')}")
        else:
            print("Skipped (no JSON)")
    except Exception as e:
        print(f"Error: {e}")

# --- 4. Chunk & Batch Insert into MongoDB ---
text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=150)
chunked_docs = text_splitter.split_documents(cleaned_pages)

vectorstore = MongoDBAtlasVectorSearch(embedding=embeddings, collection=collection)

batch_size = 50
for i in range(0, len(chunked_docs), batch_size):
    batch = chunked_docs[i : i + batch_size]
    vectorstore.add_documents(batch)
    print(f"Inserted chunks {i + 1} to {i + len(batch)}")