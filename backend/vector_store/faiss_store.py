import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT_ROOT))

from langchain_community.vectorstores import FAISS

from backend.ingestion.document_loader import load_local_documents
from backend.ingestion.chunking import split_documents
from backend.ingestion.embedding import get_embedding_model


FAISS_DIR = PROJECT_ROOT / "backend" / "data" / "faiss_index"


def create_faiss_store():
    # 1. Load original documents
    documents = load_local_documents()

    # 2. Split documents into chunks
    chunks = split_documents(documents)

    # 3. Initialize embedding model
    embeddings = get_embedding_model()

    # 4. Create FAISS vector store
    vector_store = FAISS.from_documents(
        documents=chunks,
        embedding=embeddings,
    )

    # 5. Create directory if it doesn't exist
    FAISS_DIR.mkdir(parents=True, exist_ok=True)

    # 6. Save FAISS index locally
    vector_store.save_local(str(FAISS_DIR))

    print("FAISS index created successfully!")
    print("Original documents:", len(documents))
    print("Total chunks stored:", len(chunks))
    print("Index location:", FAISS_DIR)


def main():
    create_faiss_store()


if __name__ == "__main__":
    main()
