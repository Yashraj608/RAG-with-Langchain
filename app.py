import os
from src.data_loader import load_all_documents
from src.vectorStore import FaissVectorStore
from src.Search import RAGSearch

# Example usage
if __name__ == "__main__":
    docs = load_all_documents("Data")
    persist_dir = "faiss_store"
    store = FaissVectorStore(persist_dir)

    faiss_path = os.path.join(persist_dir, "faiss.index")
    meta_path = os.path.join(persist_dir, "metadata.pkl")

    if os.path.exists(faiss_path) and os.path.exists(meta_path):
        store.load()
    else:
        print("[INFO] No existing FAISS index found. Building a new one...")
        store.build_from_documents(docs)

    rag_search = RAGSearch(persist_dir=persist_dir)
    query = "Whats the history of pakistan tourism ?"
    summary = rag_search.search_and_summarize(query, top_k=3)
    print("Summary:", summary)