# RAG Project

This project implements a simple Retrieval-Augmented Generation (RAG) pipeline for searching and summarizing content from local documents such as PDFs and text files.

## What this project does

The application:
- loads documents from the Data folder,
- splits them into smaller chunks,
- generates embeddings using Sentence Transformers,
- stores them in a FAISS vector index,
- retrieves relevant chunks for a user query,
- optionally uses Groq LLM for summarization.

## Project structure

- app.py: main entry point for running the pipeline
- src/data_loader.py: loads PDFs, TXT, CSV, Excel, Word, and JSON files
- src/embedding.py: handles chunking and embedding generation
- src/vectorStore.py: builds and loads the FAISS vector store
- src/Search.py: performs retrieval and optional LLM-based summarization
- Data/: sample documents used by the project
- faiss_store/: generated FAISS index and metadata files
- Notebook/: notebooks used for experimentation and development

## Requirements

This project uses Python 3.11+ and dependencies listed in pyproject.toml or requirements.txt.

Main packages include:
- langchain
- langchain-community
- langchain-core
- langchain-groq
- sentence-transformers
- faiss-cpu
- chromadb
- pypdf / pymupdf

## Setup

1. Create and activate a virtual environment
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```

2. Install dependencies
   ```bash
   pip install -r requirements.txt
   ```

3. Set your Groq API key (optional for LLM summarization)
   ```bash
   set GROQ_API_KEY=your_api_key_here
   ```

## Run the project

```bash
python app.py
```

This will:
- scan the Data folder,
- build or load a FAISS index,
- run a sample query,
- print a summary based on the retrieved documents.

## Notes

- If no FAISS index exists yet, the app will build one automatically.
- If no Groq API key is provided, the app will return retrieved context instead of generating an LLM summary.
- The project includes notebooks in the Notebook folder for exploring the pipeline step by step.

## Example use case

You can use this project to build a local document search assistant for:
- study notes,
- academic PDFs,
- articles,
- knowledge bases,
- internal documentation.
