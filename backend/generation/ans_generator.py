
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

# Initialize OpenAI model
llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0
)

# Define prompt
prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are an AI assistant that answers questions
        using the provided retrieved context.

        Rules:
        1. Answer only using the provided context.
        2. Do not invent or assume information.
        3. If the answer is unavailable, say so clearly.
        4. Give concise and direct answers.
        5. Include units when answering weather questions.
        """
    ),
    (
        "human",
        """
        User Question:
        {question}

        Retrieved Context:
        {context}

        Generate the final answer.
        """
    )
])


def generate_answer(query: str, context: str) -> str:

    chain = prompt | llm

    response = chain.invoke({
        "question": query,
        "context": context
    })

    return response.content
