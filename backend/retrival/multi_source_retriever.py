
import sys
from pathlib import Path
import re


PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT_ROOT))

from langchain_community.vectorstores import FAISS
from backend.ingestion.embedding import get_embedding_model
from backend.sources.api_sources import (
    get_city_coordinates,
    fetch_current_weather,
)
from backend.retrival.result_merge import process_results
from backend.generation.ans_generator import generate_answer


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

def extract_city_from_query(query: str) -> str:
    patterns = [
        r"weather\s+(?:in|at|for)\s+(.+?)(?:\?|$)",
        r"(?:in|at)\s+(.+?)\s+weather(?:\?|$)",
    ]

    for pattern in patterns:
        match = re.search(pattern, query, re.IGNORECASE)

        if match:
            return match.group(1).strip()

    raise ValueError("Please mention a city in your weather question.")

def split_questions(user_input: str) -> list[str]:

    questions = re.split(r"[?!;\n]+|\.", user_input)

    return [
        question.strip()
        for question in questions
        if question.strip()
    ]

def retrieve_weather(city: str):

    location = get_city_coordinates(city)

    weather = fetch_current_weather(
        latitude=location["latitude"],
        longitude=location["longitude"],
        timezone=location["timezone"],
    )

    return {
        "source": "Open-Meteo API",
        "location": location["name"],
        "region": location.get("admin1"),
        "country": location["country"],
        "weather": weather["current"],
        "units": weather["current_units"],
    }

   

def main():

    print("\n===== MULTI-SOURCE AI ASSISTANT =====")
    print("Ask one or multiple questions.")
    print("Type 'exit' to stop.\n")

    while True:

        user_input = input("You: ").strip()
       

        if user_input.lower() in ["exit", "quit"]:
            print("Assistant: Goodbye!")
            break

        if not user_input:
            print("Please enter a question.")
            continue

        # STEP 1: Split user message
        questions = split_questions(user_input)

        print(f"\nDetected {len(questions)} question(s).")

        final_answers = []

        # STEP 2: Process each question separately
        for index, query in enumerate(questions, start=1):

            print(f"\nProcessing question {index}: {query}")

            stage = "source retrieval"

            try:
                local_results = []
                api_results = None

                # STEP 3: Select appropriate source
                if "weather" in query.lower():

                    stage = "weather API"

                    city = extract_city_from_query(query)
                    api_results = retrieve_weather(city)

                else:

                    stage = "FAISS retrieval"

                    local_results = retrieve_local_documents(
                        query=query,
                        k=3
                    )

                # STEP 4: Merge retrieved data
                stage = "result merging"

                merged_result = process_results(
                    local_results=local_results,
                    api_results=api_results
                )

                # STEP 5: Generate answer
                stage = "OpenAI answer generation"

                answer = generate_answer(
                    query=query,
                    context=merged_result["response"]
                )

                final_answers.append(
                    f"Q{index}: {query}\nAnswer: {answer}"
                )

            except Exception as error:

                print(f"Error during {stage}: {error}")

                final_answers.append(
                    f"Q{index}: {query}\n"
                    f"Answer: Unable to process this question."
                )

        # STEP 6: Display all answers
        print("\n========== FINAL RESPONSE ==========")

        for answer in final_answers:
            print("\n" + answer)

        print("\n" + "=" * 40)


if __name__ == "__main__":
    main()

