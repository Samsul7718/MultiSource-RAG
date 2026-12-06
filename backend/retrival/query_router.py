
from typing import Literal, Optional
from dotenv import load_dotenv
from pydantic import BaseModel, Field
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()
# 1. Define the routing output structure
class QueryRoute(BaseModel):

    source: Literal["local", "api", "both"] = Field(
        description="Which data source should handle the query?"
    )

    city: Optional[str] = Field(
        default=None,
        description="City name if the query requires weather information."
    )


# 2. Initialize OpenAI
llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0
)


# 3. Define router prompt
router_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are a query routing assistant.

        Decide which source should handle the user's question.

        Available sources:

        1. local:
           Use for company policies, documents,
           employee information, refunds, and stored knowledge.

        2. api:
           Use for current weather, temperature,
           forecasts, and weather-related information.

        3. both:
           Use when the question requires BOTH
           local documents and weather API information.

        Rules:
        - Understand the meaning, not just keywords.
        - Extract the city when weather information is needed.
        - If no city is provided, return city as null.
        - Do not answer the user's question.
        - Only classify the query.
        """
    ),
    (
        "human",
        "User query: {query}"
    )
])


# 4. Create structured router
router_chain = (
    router_prompt
    | llm.with_structured_output(QueryRoute)
)


# 5. Routing function
def route_query(query: str) -> QueryRoute:

    result = router_chain.invoke({
        "query": query
    })

    return result

if __name__ == "__main__":

    test_queries = [
        "How many annual leave days do employees get?",
        "What is the temperature in Mumbai?",
        "Explain the refund policy and tell me Mumbai's weather.",
        "Will I need an umbrella in Kolkata?"
    ]

    for query in test_queries:

        result = route_query(query)

        print("\nQuestion:", query)
        print("Source:", result.source)
        print("City:", result.city)