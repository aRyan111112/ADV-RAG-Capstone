# Advanced RAG Assistant

A Retrieval-Augmented Generation (RAG) app that answers questions about your own documents and cites its sources. Built with Python, LangChain, Google Gemini, FAISS and Streamlit.

The repository includes sample documents for a fictional company, TechNova, so you can try it without preparing your own data.

## Features

- **Multi-query retrieval:** Gemini rewrites each question in several ways, resolving follow-ups from chat history.
- **Hybrid search:** semantic vector search and BM25 keyword search, merged with Reciprocal Rank Fusion.
- **Parent-child chunking:** small chunks are searched, larger parent chunks are sent to the model.
- **Reranking:** a cross-encoder reorders candidates, with a keyword-overlap fallback if it cannot load.
- **Context refinement:** low-scoring chunks are dropped and context is capped by a character budget.
- **Citations and memory:** answers list their sources and follow the recent conversation.
- **Streamlit UI:** upload documents, build or update the index, and inspect each retrieval step.

## How It Works

```mermaid
flowchart TD
    subgraph Indexing
        A[PDF / DOCX / TXT] --> B[Load and clean]
        B --> C[Parent chunks]
        C --> D[Child chunks]
        D --> E[(FAISS index)]
        C --> F[(doc_store.json)]
        D --> F
    end
    subgraph Answering
        Q[Question + chat history] --> M[Multi-query generation]
        M --> H[Vector search + BM25]
        H --> R[Rank fusion]
        R --> P[Parent recovery]
        P --> X[Reranking]
        X --> Y[Context refinement]
        Y --> G[Gemini answer + sources]
    end
    E --> H
    F --> H
    F --> P
```

## Tech Stack

| Layer | Tool |
|---|---|
| Language | Python 3.10+ |
| Framework | LangChain |
| LLM | Google Gemini (`gemini-3.5-flash-lite` by default) |
| Embeddings | `gemini-embedding-001` |
| Vector store | FAISS (local) |
| Keyword search | BM25 (`rank-bm25`) |
| Reranker | `cross-encoder/ms-marco-MiniLM-L-6-v2` |
| UI | Streamlit |

## Getting Started

### Prerequisites

- Python 3.10 or newer
- A Google Gemini API key from [Google AI Studio](https://aistudio.google.com/)

### Installation

```bash
git clone https://github.com/aRyan111112/ADV-RAG-Capstone.git
cd ADV-RAG-Capstone

python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

pip install -r requirements.txt
pip install langchain-google-genai sentence-transformers
```

`sentence-transformers` installs PyTorch. If that fails on your machine, leave it out and set `RERANKER=simple` in `.env`.

### Configuration

```bash
cp .env.sample .env             # Windows: copy .env.sample .env
```

Then add your key to `.env`:

```env
GOOGLE_API_KEY=your_api_key_here
```

### Run

```bash
python scripts/build_index.py   # build the index from data/documents
streamlit run app.py            # start the app
```

To check that your key can reach the Gemini models, run `python test.py`.

## Usage

1. Build the index with the command above, or click **Build Vector DB** in the sidebar.
2. Ask a question in the chat box.
3. Turn on **Show Retrieval Details** to see the generated queries, retrieved chunks, reranked chunks and final context.

To add your own documents, upload them, click **Save uploaded files**, then **Update Vector DB**.

| Button | Action |
|---|---|
| Build Vector DB | Rebuilds the index from everything in `data/documents` |
| Update Vector DB | Embeds only chunks that are not indexed yet |
| Clear / Rebuild | Deletes the index (build again afterwards) |
| Clear conversation | Resets chat history |

### Sample Questions

- How many days of paid annual leave do employees get?
- How much does the NovaCloud Growth plan cost?
- What is the minimum password length?
- Are SMS codes accepted as a second factor?

## Settings

All are optional environment variables, set in `.env`. Defaults below are the ones in `config.py`; values in `.env` override them.

| Variable | Default | Description |
|---|---|---|
| `GOOGLE_CHAT_MODEL` | `gemini-3.5-flash-lite` | Chat model |
| `GOOGLE_EMBEDDING_MODEL` | `gemini-embedding-001` | Embedding model |
| `PARENT_CHUNK_SIZE` / `PARENT_CHUNK_OVERLAP` | 1600 / 200 | Parent chunk size and overlap (characters) |
| `CHILD_CHUNK_SIZE` / `CHILD_CHUNK_OVERLAP` | 400 / 60 | Child chunk size and overlap (characters) |
| `VECTOR_TOP_K` / `BM25_TOP_K` | 2 / 2 | Results per query from each search |
| `HYBRID_TOP_K` | 2 | Candidates kept after fusion |
| `RERANK_TOP_K` | 2 | Chunks kept after reranking |
| `MIN_RERANK_SCORE` | -4.0 | Relevance threshold |
| `MAX_CONTEXT_CHARS` | 8000 | Context budget |
| `MEMORY_WINDOW` | 4 | Question/answer pairs remembered |
| `RERANKER` | `cross-encoder` | `cross-encoder` or `simple` |

Rebuild the index after changing the embedding model or chunk settings.

## Project Structure

```text
ADV-RAG-Capstone/
├── app.py                 # Streamlit interface
├── config.py              # Settings and paths
├── llm_client.py          # Gemini chat and embedding clients
├── test.py                # Gemini connection check
├── requirements.txt
├── .env.sample
├── data/documents/        # Sample TechNova documents
├── scripts/
│   └── build_index.py     # Command-line index builder
└── src/
    ├── ingestion.py       # Loading, cleaning, metadata
    ├── chunking.py        # Parent-child splitting
    ├── indexing.py        # Build, update, load, clear the index
    ├── retrieval.py       # Multi-query, hybrid search, parent recovery
    ├── reranking.py       # Cross-encoder and fallback reranker
    ├── refinement.py      # Filtering, context budget, citations
    ├── memory.py          # Conversation history
    └── rag_pipeline.py    # End-to-end pipeline
```

## Known Limitations

- Pinecone support is incomplete; use `VECTOR_DB=faiss`.
- The number of query variants is fixed at 3 unless set through `NUM_QUERY_VARIENTS` (the spelling `config.py` currently reads).
- **Update Vector DB** matches chunks by file name and position, so edits to an indexed file are not picked up. Use **Build Vector DB** instead.
- Chat history is kept only for the current session.

## Author

**Aryan Verma** ([@aRyan111112](https://github.com/aRyan111112))
