
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT_ROOT))

from langchain_community.vectorstores import FAISS
from backend.ingestion.embedding import get_embedding_model


FAISS_DIR = PROJECT_ROOT / "backend" / "data" / "faiss_index"


def retrieve_local_documents(query: str, k: int = 3):
    embeddings = get_embedding_model()

    vector_store = FAISS.load_local(
        str(FAISS_DIR),
        embeddings,
        allow_dangerous_deserialization=True,
    )

    results = vector_store.similarity_search(
        query,
        k=k,
    )

    return results


def main():
    queries = [
       "How many days do customers have to request a refund?",
       "How many annual leave days do employees get?",
    ]

    for index, query in enumerate(queries, start=1):

        print(f"\n========== QUESTION {index} ==========")
        print("User Question:", query)

        results = retrieve_local_documents(query, k=3)

        print("Number of results:", len(results))


        for result_index, doc in enumerate(results, start=1):
            print(f"\n--- Result {result_index} ---")
            print("Source:", doc.metadata.get("source_name"))
            print("Content:", doc.page_content)

        print("\n" + "=" * 50)

if __name__ == "__main__":
    main()
