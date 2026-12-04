import sys
from pathlib import Path
import os
from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings

PROJECT_ROOT = Path(__file__).resolve().parents[2]

# Add project root to Python's import path
sys.path.insert(0, str(PROJECT_ROOT))

from backend.ingestion.chunking import split_documents
from backend.ingestion.document_loader import load_local_documents

load_dotenv()

EMBEDDING_MODEL = "text-embedding-3-small"


def get_embedding_model():
    return OpenAIEmbeddings(
        model=EMBEDDING_MODEL,
        dimensions=512,
        api_key=os.getenv("OPENAI_API_KEY"),
    )


def main():
    # Step 1: Load original documents
    documents = load_local_documents()

    # Step 2: Split documents into chunks
    chunks = split_documents(documents)

    # Step 3: Initialize embedding model
    embeddings = get_embedding_model()

    # Step 4: Extract text from every chunk
    texts = [chunk.page_content for chunk in chunks]

    # Step 5: Generate embeddings for all chunks
    vectors = embeddings.embed_documents(texts)

    print("Total chunks:", len(chunks))
    print("Total vectors:", len(vectors))

    for index, (chunk, vector) in enumerate(zip(chunks, vectors), start=1):
        print(f"\n--- CHUNK {index} ---")
        print("Text:", chunk.page_content[:150])
        print("Vector dimensions:", len(vector))
        print("First 5 vector values:", vector[:5])
        print("Metadata:", chunk.metadata)


if __name__ == "__main__":
    main()

