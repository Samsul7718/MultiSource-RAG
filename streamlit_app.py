
import streamlit as st

from backend.retrival.multi_source_retriever import (
    retrieve_local_documents,
    retrieve_weather
)

from backend.retrival.query_router import route_query

from backend.retrival.result_merge import process_results

from backend.generation.ans_generator import generate_answer


# --------------------------------
# PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="Multi-Source AI Assistant",
    page_icon="🤖",
    layout="centered"
)


# --------------------------------
# PAGE HEADER
# --------------------------------

st.title("🤖 Multi-Source AI Assistant")

st.caption(
     "Ask questions about refund policy"
    "Ask questions about employee leave policy"
    "or get current weather information for your location."
)


# --------------------------------
# SESSION STATE
# --------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []


# --------------------------------
# BACKEND PROCESSING
# --------------------------------

def process_question(query):

    # Step 1: Route the query
    routing = route_query(query)

    local_results = []
    api_results = None

    # Step 2: Retrieve local documents
    if routing.source in ["local", "both"]:

        local_results = retrieve_local_documents(
            query=query,
            k=3
        )

    # Step 3: Retrieve external API data
    if routing.source in ["api", "both"]:

        city = routing.city

        if not city:
            raise ValueError(
                "Please specify a city for weather information."
            )

        api_results = retrieve_weather(city)

    # Step 4: Merge retrieved results
    merged_result = process_results(
        local_results=local_results,
        api_results=api_results
    )

    # Step 5: Generate final answer
    answer = generate_answer(
        query=query,
        context=merged_result["response"]
    )

    return {
        "answer": answer,
        "source": routing.source,
        "city": routing.city,
        "context": merged_result["response"],
        "total_results": merged_result["total_results"]
    }


# --------------------------------
# DISPLAY PREVIOUS MESSAGES
# --------------------------------

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

        if message["role"] == "assistant" and "details" in message:

            with st.expander("View retrieval details"):

                st.write(
                    "Selected source:",
                    message["details"]["source"]
                )

                st.write(
                    "Detected city:",
                    message["details"]["city"]
                )

                st.write(
                    "Retrieved results:",
                    message["details"]["total_results"]
                )

                st.text_area(
                    "Merged context",
                    value=message["details"]["context"],
                    height=200,
                    disabled=True,
                    key=message["details"]["key"]
                )


# --------------------------------
# USER INPUT
# --------------------------------

user_query = st.chat_input("Ask me about refund,leave & weather...")

if user_query:

    # Display user question
    st.session_state.messages.append({
        "role": "user",
        "content": user_query
    })

    with st.chat_message("user"):
        st.markdown(user_query)

    # Generate assistant response
    with st.chat_message("assistant"):

        with st.spinner("Searching and generating answer..."):

            try:

                result = process_question(user_query)

                # Display final answer
                st.markdown(result["answer"])

                # Prepare retrieval details
                details = {
                    "source": result["source"],
                    "city": result["city"],
                    "total_results": result["total_results"],
                    "context": result["context"],
                    "key": f"context_{len(st.session_state.messages)}"
                }

                # Display retrieval details immediately
                with st.expander("View retrieval details"):

                    st.write(
                        "Selected source:",
                        details["source"]
                    )

                    st.write(
                        "Detected city:",
                        details["city"]
                    )

                    st.write(
                        "Retrieved results:",
                        details["total_results"]
                    )

                    st.text_area(
                        "Merged context",
                        value=details["context"],
                        height=200,
                        disabled=True,
                        key=details["key"]
                    )

                # Save answer and details in session state
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": result["answer"],
                    "details": details
                })

            except Exception as error:

                error_message = f"Something went wrong: {error}"

                st.error(error_message)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": error_message
                })
