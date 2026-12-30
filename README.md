<a id="top"></a>

<div align="center">

<a href="https://github.com/harshavardhanpatnaik/hybrid-rag-mongodb-ollama">
  <img width="100%" src="https://capsule-render.vercel.app/api?type=waving&color=0:001E2B,45:00684A,100:00A86B&height=230&section=header&text=Hybrid%20RAG&fontSize=68&fontColor=FFFFFF&fontAlignY=36&animation=fadeIn&desc=MongoDB%20Atlas%20%E2%80%A2%20Ollama%20%E2%80%A2%20Kaggle&descSize=20&descAlignY=58" alt="Hybrid RAG — MongoDB Atlas, Ollama and Kaggle" />
</a>

<a href="https://github.com/harshavardhanpatnaik/hybrid-rag-mongodb-ollama">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=22&duration=3200&pause=1400&color=00ED64&center=true&vCenter=true&repeat=true&width=760&height=55&lines=Local+Embeddings.+Remote+Intelligence.;MongoDB+Atlas+Vector+Search+%2B+LangChain;30B+LLM+on+Kaggle+Dual+T4+GPUs;Zero-Thinking+Proxy+%7C+~25-50s+%E2%86%92+~1-2s" />
    <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=22&duration=3200&pause=1400&color=00684A&center=true&vCenter=true&repeat=true&width=760&height=55&lines=Local+Embeddings.+Remote+Intelligence.;MongoDB+Atlas+Vector+Search+%2B+LangChain;30B+LLM+on+Kaggle+Dual+T4+GPUs;Zero-Thinking+Proxy+%7C+~25-50s+%E2%86%92+~1-2s" alt="Local embeddings, MongoDB Atlas Vector Search and remote 30B inference with a Zero-Thinking Proxy" />
  </picture>
</a>

<p>
  <a href="#architecture"><b>Architecture</b></a> &nbsp;·&nbsp;
  <a href="#latency-comparison"><b>Latency</b></a> &nbsp;·&nbsp;
  <a href="#tech-stack-and-models"><b>Tech Stack</b></a> &nbsp;·&nbsp;
  <a href="#setup-and-usage"><b>Setup</b></a> &nbsp;·&nbsp;
  <a href="#zero-thinking-proxy"><b>Proxy</b></a> &nbsp;·&nbsp;
  <a href="#troubleshooting"><b>Troubleshooting</b></a>
</p>

<br />

<p>
  A cost-efficient, production-structured <b>Hybrid RAG pipeline</b> combining local Ollama embeddings, <b>MongoDB Atlas Vector Search</b>, and a self-hosted <b>30B LLM</b> running on Kaggle Dual T4 GPUs through a custom <b>Zero-Thinking Proxy</b> and Cloudflare Quick Tunnel.
</p>

<p>
  <img src="https://img.shields.io/badge/Python-3.11-2563EB?style=for-the-badge&logo=python&logoColor=FFD43B&labelColor=15232D" alt="Python 3.11" />
  <img src="https://img.shields.io/badge/LangChain-LCEL-00695C?style=for-the-badge&logo=langchain&logoColor=FFFFFF&labelColor=15232D" alt="LangChain LCEL" />
  <img src="https://img.shields.io/badge/MongoDB_Atlas-Vector_Search-00684A?style=for-the-badge&logo=mongodb&logoColor=00ED64&labelColor=15232D" alt="MongoDB Atlas Vector Search" />
</p>
<p>
  <img src="https://img.shields.io/badge/Ollama-Local_%26_Remote-475569?style=for-the-badge&logo=ollama&logoColor=FFFFFF&labelColor=15232D" alt="Ollama Local and Remote" />
  <img src="https://img.shields.io/badge/Kaggle-Dual_T4_GPU-0369A1?style=for-the-badge&logo=kaggle&logoColor=20BEFF&labelColor=15232D" alt="Kaggle Dual T4 GPU" />
  <img src="https://img.shields.io/badge/Cloudflare-Quick_Tunnel-C2410C?style=for-the-badge&logo=cloudflare&logoColor=FB923C&labelColor=15232D" alt="Cloudflare Quick Tunnel" />
</p>

<br />

<table>
  <tr>
    <th align="center">🧠 Primary LLM</th>
    <th align="center">⚡ GPU Compute</th>
    <th align="center">📐 Embeddings</th>
    <th align="center">🗄️ Indexed Chunks</th>
  </tr>
  <tr>
    <td align="center"><strong>30B</strong><br /><sub>Parameters</sub></td>
    <td align="center"><strong>2 × T4</strong><br /><sub>~30 GB VRAM</sub></td>
    <td align="center"><strong>768</strong><br /><sub>Dimensions</sub></td>
    <td align="center"><strong>147</strong><br /><sub>Sample PDF</sub></td>
  </tr>
</table>

</div>

---

## Latency Comparison

The custom Zero-Thinking Proxy reduces response latency by directing Muse to generate its answer immediately instead of producing a full internal reasoning sequence.

<div align="center">

<table>
  <tr>
    <th align="left">Inference Mode</th>
    <th align="left">Relative Latency</th>
    <th align="center">Response Time</th>
  </tr>
  <tr>
    <td>🟠 Full Thinking</td>
    <td><code>█████████████████████████</code></td>
    <td align="center"><strong>~25–50s</strong></td>
  </tr>
  <tr>
    <td>🟢 Zero-Thinking Proxy</td>
    <td><code>█</code></td>
    <td align="center"><strong>~1–2s</strong></td>
  </tr>
</table>

<sub>Bars represent the upper bounds of the reported response-time ranges. Shorter is faster.</sub>

</div>

> [!IMPORTANT]
> These timings reflect the project's reported Muse inference behavior. Disabling full thinking can reduce accuracy on complex multi-step reasoning and strict metadata extraction tasks.

<p align="center">
  <a href="#zero-thinking-proxy"><strong>Explore how the proxy works →</strong></a>
</p>

---

## Architecture

Running a 30B parameter model locally requires substantial hardware, while embedding every PDF chunk remotely introduces unnecessary latency.

This project distributes the workload across a **local Windows machine**, **MongoDB Atlas**, and **Kaggle Dual T4 GPUs**.

```mermaid
flowchart TB
    subgraph Local["01 · Local Machine — Windows / Python 3.11"]
        PDF["mongodb.pdf"]
        Ingest["ingest.py<br/>One-time ingestion"]
        Query["query.py<br/>LCEL RAG Chain"]
        Embed["OllamaEmbeddings<br/>nomic-embed-text:latest<br/>127.0.0.1:11434"]

        PDF -->|Load PDF| Ingest
        Ingest -->|Embed chunks| Embed
        Query -->|Embed question| Embed
    end

    subgraph Atlas["02 · MongoDB Atlas"]
        DB[("rag_db.docs<br/>147 Indexed Chunks")]
        Idx["vector_index<br/>768 dimensions · cosine<br/>Filter: hasCode"]

        DB --- Idx
    end

    subgraph Kaggle["03 · Kaggle — GPU T4 x2 / ~30 GB VRAM"]
        CF["Cloudflare Quick Tunnel<br/>trycloudflare.com"]
        Proxy["Zero-Thinking Proxy<br/>127.0.0.1:11435"]
        Ollama["Ollama Server<br/>127.0.0.1:11434"]
        Muse["muse-glimmer-30b:latest"]
        Qwen["qwen38-27b"]

        CF -->|Muse · POST /api/chat| Proxy
        Proxy -->|Raw POST /api/generate| Ollama
        CF -.->|Qwen · Direct tunnel| Ollama
        Ollama -->|Primary profile| Muse
        Ollama -.->|Alternate profile| Qwen
    end

    Embed <-->|Embeddings| DB
    Query <-->|MMR + pre_filter| Idx
    Ingest -->|Metadata tagging| CF
    Query -->|Context + question| CF

    classDef localNode fill:#DBEAFE,stroke:#2563EB,color:#172554,stroke-width:1.5px
    classDef atlasNode fill:#D1FAE5,stroke:#059669,color:#064E3B,stroke-width:1.5px
    classDef remoteNode fill:#EDE9FE,stroke:#7C3AED,color:#3B0764,stroke-width:1.5px
    classDef proxyNode fill:#FEF3C7,stroke:#D97706,color:#78350F,stroke-width:2px
    classDef modelNode fill:#CFFAFE,stroke:#0891B2,color:#164E63,stroke-width:1.5px

    class PDF,Ingest,Query,Embed localNode
    class DB,Idx atlasNode
    class CF,Ollama remoteNode
    class Proxy proxyNode
    class Muse,Qwen modelNode
```

<div align="center">
  <sub>🔵 Local processing &nbsp;·&nbsp; 🟢 Vector storage &nbsp;·&nbsp; 🟣 Remote infrastructure &nbsp;·&nbsp; 🟠 Proxy</sub>
</div>

### How data moves through the pipeline

| Stage | Execution environment | Responsibility |
| :--- | :--- | :--- |
| **01 · Load** | Local | Read `mongodb.pdf` and filter short pages |
| **02 · Tag** | Kaggle | Extract `title`, `keywords` and `hasCode` using the remote LLM |
| **03 · Embed** | Local | Split documents and generate 768-dimensional embeddings |
| **04 · Store** | MongoDB Atlas | Batch-insert documents and embeddings into `rag_db.docs` |
| **05 · Retrieve** | Local + Atlas | Embed the question and retrieve relevant chunks using MMR and metadata filtering |
| **06 · Generate** | Kaggle | Generate an answer using the retrieved context and question |

> [!NOTE]
> The solid inference path represents the primary Muse configuration. The alternate Qwen profile connects directly to Ollama on port `11434`, bypassing the Zero-Thinking Proxy.

---

## Key Highlights

<table>
  <tr>
    <td width="50%" valign="top">
      <h3>🖥️ Hybrid Compute</h3>
      <p>Generate embeddings locally with <code>nomic-embed-text:latest</code> at <code>http://127.0.0.1:11434</code> while offloading 30B LLM inference to Kaggle Dual T4 GPUs with approximately 30 GB of combined VRAM.</p>
    </td>
    <td width="50%" valign="top">
      <h3>⚡ Zero-Thinking Proxy</h3>
      <p>Intercept <code>POST /api/chat</code>, inject <code>Reasoning strength: 0.</code> into raw Muse prompts and route requests to <code>POST /api/generate</code> with <code>raw: True</code>.</p>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3>🔍 Metadata-Aware Retrieval</h3>
      <p>Combine LLM-extracted metadata with Maximal Marginal Relevance (MMR) and MongoDB Atlas <code>pre_filter</code> queries using <code>hasCode == True</code>.</p>
    </td>
    <td width="50%" valign="top">
      <h3>🧩 Auto-Detected GGUF Profiles</h3>
      <p>Discover attached <code>.gguf</code> datasets under <code>/kaggle/input</code>, select the Muse or Qwen profile, configure Dual T4 runtime flags and warm up the model to prevent Cloudflare <code>524</code> timeouts.</p>
    </td>
  </tr>
</table>

### 🔗 Separate ingestion and querying

| Pipeline | Entry point | Execution |
| :--- | :--- | :--- |
| PDF loading, metadata extraction, chunking and indexing | [`ingest.py`](./ingest.py) | One-time |
| MMR retrieval and LCEL answer generation | [`query.py`](./query.py) | Repeatable |

Separating these pipelines avoids duplicate chunks and unnecessary LLM calls during subsequent queries.

---

## Tech Stack and Models

### Core infrastructure

| Component | Technology | Configuration |
| :--- | :--- | :--- |
| **Orchestration** | Python 3.11, LangChain (LCEL) | `PyPDFLoader`, `RecursiveCharacterTextSplitter`, `RunnablePassthrough` |
| **Local embeddings** | `nomic-embed-text:latest` | Local Ollama at `http://127.0.0.1:11434`, 768 dimensions |
| **Vector database** | MongoDB Atlas | `rag_db.docs`, `vector_index`, cosine similarity and `hasCode` filter |
| **Remote compute** | Kaggle GPU T4 x2 | ~30 GB combined VRAM |
| **Tunnel** | Cloudflare Quick Tunnel | `trycloudflare.com` |
| **Proxy** | Python `ThreadingHTTPServer` | Port `11435` with `TAG_RE` cleanup |

### Remote model profiles

| | Primary profile | Alternate profile |
| :--- | :--- | :--- |
| **Model** | `Muse-Glimmer-1.5-30B-Uncensored-GGUF` | `Qwen3.8-27B` |
| **Parameters** | 30B | 27B |
| **Ollama model name** | `muse-glimmer-30b:latest` | `qwen38-27b` |
| **Profile** | Muse-Glimmer Uncensored | Abliterated Qwen |
| **Tunnel target** | Zero-Thinking Proxy | Direct Ollama |
| **Target port** | `11435` | `11434` |

---

## Project Structure

```text
hybrid-rag-mongodb-ollama/
├── ingest.py          # PDF load → LLM tagging → chunking → MongoDB upload
├── query.py           # MMR vector search + LCEL RAG chain
├── mongodb.pdf        # Sample knowledge base PDF
├── requirements.txt   # Minimal Python dependencies
├── .env.example       # Environment variable template
└── .gitignore         # Excludes .env and Python cache files
```

---

## Setup and Usage

### Prerequisites

- Python `3.11`
- Local Ollama with `nomic-embed-text:latest` available
- MongoDB Atlas cluster
- Kaggle notebook with **GPU T4 x2** enabled for remote inference
- Supported `.gguf` dataset attached to the Kaggle notebook

### 01 — Clone and install dependencies

```powershell
git clone https://github.com/harshavardhanpatnaik/hybrid-rag-mongodb-ollama.git
cd hybrid-rag-mongodb-ollama
pip install -r requirements.txt
```

### 02 — Configure environment variables

Copy `.env.example` to `.env`.

```powershell
Copy-Item .env.example .env
```

Fill in your MongoDB connection string and Cloudflare tunnel URL.

```env
MONGO_URL=mongodb+srv://<username>:<password>@<cluster>.mongodb.net
KAGGLE_URL=https://<your-tunnel-url>.trycloudflare.com
```

> [!WARNING]
> Never commit `.env` or expose your MongoDB credentials. Keep `.env.example` free of real credentials.

> [!TIP]
> **Running locally without Kaggle**
>
> Set `KAGGLE_URL` to `http://127.0.0.1:11434` and configure a locally available Ollama model name for inference.

### 03 — Start the Kaggle remote LLM

Open a Kaggle notebook, enable **GPU T4 x2**, and attach your `.gguf` dataset using **+ Add Input**.

Run the Kaggle master script to initialize the remote inference environment.

<details>
<summary><strong>⚙️ Expand the complete Kaggle master script workflow</strong></summary>

<br />

#### Step 1 · Detect the model

The script automatically discovers the `.gguf` file under `/kaggle/input` and selects the corresponding runtime profile.

- `Muse-Glimmer-1.5-30B-Uncensored-GGUF`
- `Qwen3.8-27B`

#### Step 2 · Install dependencies

The script installs the required system packages and Ollama.

- `zstd`
- `pciutils`
- Ollama via `ollama.com/install.sh`

#### Step 3 · Configure the Ollama server

The script starts `ollama serve` on `0.0.0.0:11434` with the following runtime configuration.

| Environment variable | Value |
| :--- | :--- |
| `CUDA_VISIBLE_DEVICES` | `"0,1"` |
| `OLLAMA_FLASH_ATTENTION` | `"1"` |
| `OLLAMA_KV_CACHE_TYPE` | `"q8_0"` |
| `OLLAMA_MAX_LOADED_MODELS` | `"1"` |
| `OLLAMA_NUM_PARALLEL` | `"1"` |

#### Step 4 · Create the model

The script builds `/tmp/Modelfile` and creates the Ollama model.

| Setting | Value |
| :--- | :--- |
| `num_ctx` | `4096` |
| `keep_alive` | `"30m"` |

#### Step 5 · Warm up the model

The script sends a warm-up request to `POST /api/generate` with `num_predict: 10`.

This absorbs the approximately **2–3 minute cold load** before the tunnel handles inference requests, helping prevent Cloudflare `524` timeouts.

#### Step 6 · Select the inference endpoint

| Profile | Endpoint |
| :--- | :--- |
| Muse | Zero-Thinking Proxy at `127.0.0.1:11435` |
| Qwen | Direct Ollama access on port `11434` |

#### Step 7 · Start the Cloudflare Quick Tunnel

The script starts the tunnel, waits `15s` for DNS propagation and prints the generated `KAGGLE_URL`.

</details>

<br />

Copy the generated URL into your local `.env` file.

```env
KAGGLE_URL=https://<your-tunnel-url>.trycloudflare.com
```

> [!IMPORTANT]
> Cloudflare Quick Tunnel URLs change when the tunnel restarts. Update `KAGGLE_URL` whenever a new URL is generated.

### 04 — Start the local embeddings server

Open a separate terminal on your local machine.

```powershell
ollama serve
```

Keep this terminal running during ingestion and querying.

> [!CAUTION]
> Do not set `OLLAMA_HOST` globally. Redirecting the local Ollama client to Kaggle can prevent the embedding pipeline from finding `nomic-embed-text:latest`.

### 05 — Run data ingestion

```powershell
python ingest.py
```

The ingestion pipeline performs the following operations.

| Stage | Configuration |
| :--- | :--- |
| **Document loading** | Load `mongodb.pdf` and filter short pages |
| **Metadata extraction** | Extract JSON containing `title`, `keywords` and `hasCode` |
| **Text splitting** | `chunk_size=500`, `chunk_overlap=150` |
| **Embedding generation** | Local `nomic-embed-text:latest` |
| **Batch insertion** | MongoDB Atlas collection `rag_db.docs` |

> [!TIP]
> Run ingestion once for the sample knowledge base. Use `query.py` for subsequent questions to avoid duplicate chunks and repeated metadata extraction calls.

### 06 — Create the MongoDB Atlas Vector Search index

Navigate through the MongoDB Atlas interface.

**Search & Vector Search** → **Create Search Index** → **Vector Search** → **Bring your own embeddings** → **JSON Editor**

Configure the index using the following values.

| Property | Value |
| :--- | :--- |
| Database | `rag_db` |
| Collection | `docs` |
| Index name | `vector_index` |
| Vector field | `embedding` |
| Dimensions | `768` |
| Similarity | `cosine` |
| Filter field | `hasCode` |

Paste the following index definition into the JSON Editor.

```json
{
  "fields": [
    {
      "type": "vector",
      "path": "embedding",
      "numDimensions": 768,
      "similarity": "cosine"
    },
    {
      "type": "filter",
      "path": "hasCode"
    }
  ]
}
```

> [!IMPORTANT]
> Wait until the index status shows **`READY`** before running vector search queries.

### 07 — Run vector search and RAG queries

```powershell
python query.py
```

The query pipeline combines local question embeddings, MongoDB Atlas vector retrieval, metadata filtering and remote LLM generation through an LCEL RAG chain.

<details>
<summary><strong>✅ Pre-query checklist</strong></summary>

<br />

- [ ] Local Ollama is running on `127.0.0.1:11434`.
- [ ] `nomic-embed-text:latest` is available locally.
- [ ] The Kaggle model has completed its warm-up.
- [ ] `KAGGLE_URL` contains the current Cloudflare tunnel URL.
- [ ] `MONGO_URL` contains the correct MongoDB Atlas connection string.
- [ ] `ingest.py` has completed successfully.
- [ ] `vector_index` exists on `rag_db.docs`.
- [ ] The Atlas Vector Search index status is `READY`.
- [ ] The query terminal has no unintended `OLLAMA_HOST` override.

</details>

---

## Zero-Thinking Proxy

The custom Python proxy sits between Cloudflare and the Kaggle Ollama server at `127.0.0.1:11435`.

It converts incoming chat requests into raw Muse generation prompts and cleans the generated response before returning it to the client.

<div align="center">

| Incoming request | Proxy behavior | Upstream endpoint |
| :--- | :--- | :--- |
| `POST /api/chat` | Raw Muse prompt conversion | `POST /api/generate` |
| Other endpoints | Pass through unchanged | Ollama on `11434` |

</div>

<details>
<summary><strong>⚡ How it works — prompt conversion, stop tokens and response cleanup</strong></summary>

<br />

### 1. Prompt conversion

The proxy intercepts `POST /api/chat` and converts the message array into raw Muse formatting.

```text
<|start|>system<|message|>...<|eot|>
<|start|>user<|message|>...<|eot|>
<|start|>assistant to=user<|message|>
```

It injects the following reasoning instruction.

```text
Reasoning strength: 0.
```

The proxy forces the assistant response toward `to=user` and forwards the resulting prompt to `POST /api/generate` with `raw: True`.

### 2. Stop-token enforcement

The proxy explicitly configures the generation stop tokens.

```python
options["stop"] = ["<|eot|>", "<|eom|>"]
```

### 3. Response cleanup

Leaked control tokens are stripped using the following regular expression.

```python
TAG_RE = re.compile(r"<\|start\|>assistant\s+to=\w+<\|message\|>|<\|eom\|>|<\|eot\|>")
```

The cleanup applies to both supported response modes.

| Response mode | Content type |
| :--- | :--- |
| Streaming | `application/x-ndjson` |
| Non-streaming | `application/json` |

### 4. Structured output forwarding

When the incoming request contains a `format` value, the proxy forwards it to the generation payload.

```python
if req_data.get("format"):
    payload["format"] = req_data["format"]
```

This preserves the requested output format during the conversion from `/api/chat` to `/api/generate`.

### 5. Completion metrics

The proxy preserves Ollama completion metrics, including the following fields.

- `eval_count`
- `eval_duration`
- Other returned completion metrics

### 6. Reasoning tradeoff

| Behavior | Full Thinking | Zero-Thinking Proxy |
| :--- | :--- | :--- |
| Reasoning path | `to=self` | Forced `to=user` |
| Reported response latency | ~25–50s | ~1–2s |
| Complex multi-step reasoning | Full thinking enabled | Potential accuracy reduction |
| Strict metadata extraction | Full thinking enabled | Potential accuracy reduction |

The proxy prioritizes response latency. Tasks requiring deeper reasoning or strict metadata extraction may benefit from full thinking.

</details>

---

## Troubleshooting

### Test the Kaggle tunnel from Windows PowerShell

Replace `<your-tunnel-url>` with the current Cloudflare Quick Tunnel hostname prefix.

```powershell
ipconfig /flushdns
nslookup <your-tunnel-url>.trycloudflare.com 1.1.1.1
$env:OLLAMA_HOST="https://<your-tunnel-url>.trycloudflare.com"
ollama run muse-glimmer-30b:latest
```

### Restore local Ollama visibility

Run these commands in the same PowerShell tab after testing the remote model.

```powershell
Remove-Item Env:OLLAMA_HOST
ollama list
```

> [!TIP]
> Keep remote CLI testing isolated from the terminal running `ingest.py` or `query.py`. The embedding model must remain accessible through the local Ollama server.

<details>
<summary><strong>🛠️ Common Challenges Solved — errors, root causes and fixes</strong></summary>

<br />

| Issue | Root cause | Solution |
| :--- | :--- | :--- |
| `getaddrinfo failed` / `no such host` | Quick Tunnel URLs change on restart, and Windows caches negative DNS results | Wait `15s` on startup, run `ipconfig /flushdns` and verify DNS resolution with `1.1.1.1` |
| Local `nomic-embed-text` not found | Global `$env:OLLAMA_HOST` redirected local embeddings to Kaggle | Keep `$env:OLLAMA_HOST` unset and pass an explicit `base_url` in Python |
| `with_structured_output()` failed | The proxy initially dropped `format` when converting `/api/chat` | Forward `payload["format"]` in the proxy and retain direct JSON prompting as a fallback |
| Model identity drift and leaked tags | Forced `to=user` leaked `<\|start\|>assistant to=user<\|message\|>` | Set an explicit system prompt identity and strip control tokens using `TAG_RE` |
| `SyntaxError: U+00A0` (NBSP) | Invisible non-breaking spaces introduced when copying PDF text or code | Clean scripts and notebooks using ASCII-safe source text |
| `ConnectionError` during ingestion | The local Ollama server stopped | Keep `ollama serve` running on `127.0.0.1:11434` |

</details>

<br />

<details>
<summary><strong>🔌 Quick reference — ports, endpoints and configuration</strong></summary>

<br />

| Service | Address or identifier | Purpose |
| :--- | :--- | :--- |
| Local Ollama | `http://127.0.0.1:11434` | Generate embeddings |
| Kaggle Ollama | `0.0.0.0:11434` | Serve the remote LLM |
| Kaggle Zero-Thinking Proxy | `127.0.0.1:11435` | Convert Muse chat requests |
| Cloudflare Quick Tunnel | `https://<your-tunnel-url>.trycloudflare.com` | Provide remote access |
| Chat endpoint | `POST /api/chat` | Receive chat messages |
| Generation endpoint | `POST /api/generate` | Generate raw completions |
| MongoDB namespace | `rag_db.docs` | Store documents and embeddings |
| Vector Search index | `vector_index` | Perform cosine similarity search |
| Metadata filter | `hasCode` | Filter code-containing chunks |

</details>

---

<div align="center">

<a href="#top">
  <img src="https://img.shields.io/badge/Back_to_Top-00684A?style=for-the-badge&logo=github&logoColor=white" alt="Back to top" />
</a>

<br /><br />

<strong>Built by <a href="https://github.com/harshavardhanpatnaik">Harshavardhan Patnaik</a></strong>

<br /><br />

<sub>Python &nbsp;·&nbsp; LangChain &nbsp;·&nbsp; MongoDB Atlas &nbsp;·&nbsp; Ollama &nbsp;·&nbsp; Kaggle &nbsp;·&nbsp; Cloudflare</sub>

<img width="100%" src="https://capsule-render.vercel.app/api?type=waving&color=0:001E2B,45:00684A,100:00A86B&height=120&section=footer&animation=fadeIn" alt="" />

</div>
