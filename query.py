import os
from dotenv import load_dotenv
from pymongo import MongoClient
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_mongodb import MongoDBAtlasVectorSearch
from langchain_ollama import ChatOllama, OllamaEmbeddings

load_dotenv()

# --- 1. Config & Models ---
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
)

# --- 2. VectorStore & Retriever ---
vectorstore = MongoDBAtlasVectorSearch(
    embedding=embeddings,
    collection=collection,
    index_name="vector_index",
)

retriever = vectorstore.as_retriever(
    search_type="mmr",
    search_kwargs={
        "k": 3,
        "fetch_k": 10,
        "lambda_mult": 0.5,
        "pre_filter": {"hasCode": {"$eq": True}},
    },
)

# --- 3. RAG Chain ---
def format_docs(docs):
    return "\n\n".join(doc.page_content for doc in docs)

prompt = ChatPromptTemplate.from_template("""
Answer the question using ONLY the context below.

Context:
{context}

Question: {question}
""")

rag_chain = (
    {
        "context": retriever | format_docs,
        "question": RunnablePassthrough(),
    }
    | prompt
    | llm
    | StrOutputParser()
)

# --- 4. Run Query ---
query = "How to query documents in MongoDB?"

results = retriever.invoke(query)
print(f"\nFound {len(results)} chunks for: '{query}'")
for i, doc in enumerate(results, start=1):
    print(f"\n--- Chunk {i} | Title: {doc.metadata.get('title')} | hasCode: {doc.metadata.get('hasCode')} ---")
    print(doc.page_content[:300])

print("\n--- Final RAG Answer ---")
print(rag_chain.invoke(query))