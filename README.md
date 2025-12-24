🧠 RAG Chatbot — Retrieval-Augmented Generation System

An end-to-end Retrieval-Augmented Generation (RAG) chatbot that answers questions strictly based on provided documents, reducing hallucinations and improving factual accuracy.

Built with FastAPI, FAISS, Sentence Transformers, and a local LLM via Ollama, along with a simple web-based chat UI.

✨ Key Features

📄 PDF Document Ingestion

✂️ Chunking with overlap for semantic continuity

🔢 Embeddings using Sentence Transformers

⚡ Semantic search using FAISS

🧠 Grounded LLM responses (no hallucinations)

🚫 Responds with “I don’t know” if answer is not in documents

🌐 FastAPI backend

💬 Web-based chat UI

🔍 Source transparency (retrieved context available)

🏗️ Project Architecture
rag-chatbot/
│
├── backend/
│   ├── app.py            # FastAPI entry point
│   ├── ingest.py         # PDF loading & chunking
│   ├── embeddings.py     # Text → vector embeddings
│   ├── vector_store.py   # FAISS vector store
│   ├── query.py          # Semantic retrieval pipeline
│   └── llm.py            # LLM wrapper (Ollama)
│
├── data/
│   └── documents/
│       └── realistic_rag_test_document.pdf
│
├── frontend/
│   ├── index.html        # Chat UI
│   ├── style.css         # Styling
│   └── script.js         # Frontend logic
│
├── requirements.txt
├── .gitignore
└── README.md

🔄 How RAG Works in This Project
User Question
   ↓
Embedding Generation
   ↓
FAISS Semantic Search
   ↓
Relevant Document Chunks
   ↓
Prompt Construction (Grounded)
   ↓
LLM Answer (Ollama)


The LLM is forced to answer only from retrieved context, preventing hallucinations.