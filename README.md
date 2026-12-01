
# 📚 Advanced RAG Assistant

An advanced **Retrieval-Augmented Generation (RAG)** application built with Python, LangChain, Google Gemini, and Streamlit. It allows users to upload documents, ask questions in natural language, and receive context-aware answers grounded in the uploaded content.

Unlike a basic RAG pipeline, this project implements advanced retrieval techniques such as **Parent-Child Chunking, Multi-Query Retrieval, Hybrid Search, Cross-Encoder Reranking, and Context Refinement** to improve retrieval relevance and answer quality.

## ✨ Features

- **Document Ingestion:** Load and process PDF, DOCX, and TXT documents.
- **Parent-Child Chunking:** Preserve document context while retrieving smaller, relevant chunks.
- **Multi-Query Retrieval:** Generate alternative search queries to improve retrieval coverage.
- **Hybrid Search:** Combine dense vector search with BM25 keyword-based retrieval.
- **Cross-Encoder Reranking:** Reorder retrieved documents based on query relevance.
- **Context Refinement:** Select the most relevant information before passing it to the LLM.
- **Conversational Memory:** Support follow-up questions using conversation history.
- **Source Citations:** Display document sources associated with generated answers.
- **Retrieval Debugging:** Inspect generated queries, retrieved chunks, reranked results, and final context.
- **Incremental Indexing:** Add documents without rebuilding the entire index.
- **Multiple Vector Databases:** Support FAISS and Pinecone.

## 🏗️ Architecture

```mermaid
flowchart TD
    A[Upload Documents] --> B[Document Ingestion]
    B --> C[Parent-Child Chunking]
    C --> D[Generate Embeddings]
    D --> E[Vector Database]

    F[User Question] --> G[Multi-Query Generation]
    G --> H[Hybrid Retrieval]

    E --> H
    H --> I[Candidate Documents]
    I --> J[Cross-Encoder Reranking]
    J --> K[Context Refinement]
    K --> L[Conversational Memory]
    L --> M[Google Gemini LLM]
    M --> N[Grounded Answer]
    N --> O[Source Citations]
```

## 🛠️ Tech Stack

| Category | Technologies |
|---|---|
| Language | Python |
| Frontend | Streamlit |
| LLM | Google Gemini |
| Embeddings | Google Gemini Embeddings |
| Orchestration | LangChain |
| Vector Database | FAISS, Pinecone |
| Keyword Retrieval | BM25 |
| Reranking | Cross-Encoder, Sentence Transformers |
| Document Processing | PyPDF, Docx2txt |

## 📂 Project Structure

```text
ADV-RAG-Capstone/
│
├── app.py
├── config.py
├── llm_client.py
│
├── src/
│   ├── ingestion.py
│   ├── chunking.py
│   ├── indexing.py
│   ├── retrieval.py
│   ├── reranking.py
│   ├── rag_pipeline.py
│   └── memory.py
│
├── scripts/
├── data/
│   └── documents/
│
├── .env.sample
├── .gitignore
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/aRyan111112/ADV-RAG-Capstone.git

cd ADV-RAG-Capstone
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment on Windows:

```powershell
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file using the provided template:

```powershell
Copy-Item .env.sample .env
```

Configure your API key and model settings:

```env
GOOGLE_API_KEY=your_google_api_key

GOOGLE_CHAT_MODEL=your_chat_model
GOOGLE_EMBEDDING_MODEL=your_embedding_model

VECTOR_DB=faiss

PINECONE_API_KEY=
PINECONE_INDEX_NAME=advanced-rag
PINECONE_NAMESPACE=default
```

Get your Google API key from [Google AI Studio](https://aistudio.google.com/).

### 5. Add Documents

Place your PDF, DOCX, and TXT files inside:

```text
data/documents/
```

You can also upload documents through the Streamlit interface.

### 6. Run the Application

```bash
streamlit run app.py
```

Open the application in your browser:

```text
http://localhost:8501
```

## 🔍 How It Works

1. **Document Ingestion:** Documents are loaded and converted into LangChain Document objects.
2. **Chunking:** Documents are divided into parent and child chunks.
3. **Embedding:** Google Gemini embedding models convert chunks into vector representations.
4. **Indexing:** Embeddings are stored in FAISS or Pinecone.
5. **Query Transformation:** The LLM generates alternative queries.
6. **Hybrid Retrieval:** Vector search and BM25 retrieve relevant candidate chunks.
7. **Reranking:** A Cross-Encoder scores and reorders retrieved documents.
8. **Context Refinement:** The most relevant information is selected.
9. **Generation:** Google Gemini generates an answer using the retrieved context and conversation history.
10. **Citations:** Relevant source documents are displayed with the answer.

## 🚀 Future Improvements

- RAG evaluation using RAGAS.
- Metadata-based document filtering.
- Streaming responses.
- Adaptive retrieval and query routing.
- Document-level access control.
- Persistent conversation storage.
- Automated retrieval and answer-quality testing.

## 🎯 Project Objective

The objective of this project is to explore advanced Retrieval-Augmented Generation techniques beyond basic vector similarity search.

It demonstrates how multiple retrieval strategies can work together to improve document retrieval, provide relevant context to LLMs, and generate grounded responses.

## 👨‍💻 Author

**Aryan Verma**

- GitHub: [@aRyan111112](https://github.com/aRyan111112)

---