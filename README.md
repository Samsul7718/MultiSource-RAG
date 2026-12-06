# MultiSource RAG — Multi-Source AI Knowledge Assistant

An intelligent AI assistant that retrieves information from multiple sources and generates context-aware answers using Large Language Models (LLMs).

Instead of depending on a single knowledge source, **MultiSource RAG** intelligently routes user queries to the appropriate source, retrieves relevant information, combines the results, and generates a clear response.

## Overview

MultiSource RAG combines Retrieval-Augmented Generation (RAG) with external API integration.

The application currently supports:

- **Local document retrieval:** Search knowledge stored in local documents using FAISS vector search.
- **Intelligent query routing:** Understand the user's question and decide whether to use local documents, external APIs, or both.
- **External API integration:** Retrieve current weather information using the Open-Meteo API.
- **Context merging:** Combine retrieved information into a unified context.
- **LLM-powered answers:** Generate natural-language responses using OpenAI.
- **Interactive interface:** Ask questions through a Streamlit chat interface.

## Architecture

```text
                 USER QUERY
                     |
                     v
             STREAMLIT INTERFACE
                     |
                     v
           INTELLIGENT QUERY ROUTER
                     |
             +-------+-------+
             |       |       |
           LOCAL    API     BOTH
             |       |       |
             v       v       v
          FAISS   WEATHER   BOTH
          SEARCH    API
             |       |
             +-------+
                     |
                     v
              RESULT MERGER
                     |
                     v
              MERGED CONTEXT
                     |
                     v
              OPENAI LLM
                     |
                     v
               FINAL ANSWER
```

## How It Works

### 1. User Query

The user enters a question through the Streamlit interface.

Examples:

- How many annual leave days do employees receive?
- What is the refund policy?
- What is the current temperature in Goa?

### 2. Intelligent Query Routing

The query router uses an LLM with structured output to identify the appropriate data source.

It supports three routing decisions:

| Route | Purpose |
|---|---|
| `local` | Retrieve information from local documents |
| `api` | Retrieve information from external APIs |
| `both` | Retrieve information from both sources |

For weather-related questions, the router also extracts the city name.

### 3. Information Retrieval

**Local retrieval — FAISS**

The system searches locally stored document embeddings to find relevant information.

**External retrieval — Open-Meteo**

For weather questions, the system:

1. Extracts the requested city.
2. Finds its geographic coordinates using geocoding.
3. Fetches current weather information.
4. Returns structured weather data.

### 4. Result Merging

The result merger combines retrieved information into a consistent structure.

It handles:

- Local document content.
- External API responses.
- Source information.
- Relevant metadata.

This creates a unified context for the language model.

### 5. Answer Generation

The merged context and original user question are passed to OpenAI.

The LLM generates a concise answer based on the retrieved information rather than relying only on its internal knowledge.

### 6. Streamlit Interface

The Streamlit interface allows users to:

- Ask questions through a chat interface.
- View generated answers immediately.
- Inspect the selected retrieval source.
- View detected city information.
- Inspect retrieved context.

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| LLM | OpenAI GPT-4o-mini |
| LLM Framework | LangChain |
| Vector Database | FAISS |
| Embedding Model | OpenAI text-embedding-3-small |
| API Integration | Open-Meteo |
| Query Routing | Pydantic Structured Output |
| User Interface | Streamlit |
| Environment Variables | python-dotenv |

## Project Structure

```text
MultiSource_RAG/
│
├── backend/
│   │
│   ├── ingestion/
│   │   ├── __init__.py
│   │   ├── document_loader.py
│   │   ├── chunking.py
│   │   └── embedding.py
│   │
│   ├── retrival/
│   │   ├── __init__.py
│   │   ├── query_router.py
│   │   ├── multi_source_retriever.py
│   │   ├── result_merge.py
│   │  
│   │
│   ├── sources/
│   │   ├── __init__.py
│   │   ├── local_sources.py
│   │   └── api_sources.py
│   │
│   └── data/
│       └── faiss_index/
│           └── FAISS index files
│
├── documents/
│   ├── leave_policy.pdf
│   ├── refund_policy.txt
│   └── technical.csv
│
├── streamlit_app.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

*Note: Update this structure if your repository contains additional modules or folders.*

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Samsul7718/MultiSource_RAG.git

cd MultiSource_RAG
```

### 2. Create a virtual environment

```bash
python3 -m venv myenv
```

Activate it:

**macOS / Linux**

```bash
source myenv/bin/activate
```

**Windows**

```bash
myenv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
OPENAI_API_KEY=your_openai_api_key
```

Never commit your API key or other secrets to GitHub.

### 5. Run the application

```bash
streamlit run streamlit_app.py
```

Open the local Streamlit URL displayed in your terminal, usually:

```text
http://localhost:8501
```

## Example Questions

**Local document retrieval**

```text
How many annual leave days do employees receive?
```

**External API retrieval**

```text
What is the current temperature in Mumbai?
```

**Other supported questions**

```text
What is the refund policy?
What is the current weather in Goa?
```

## Key Design Principles

- Modular architecture with clearly separated responsibilities.
- Intelligent source selection instead of searching every source unnecessarily.
- Unified result handling for different data sources.
- Context-grounded answer generation.
- A user-friendly interface with retrieval transparency.

## Future Improvements

- Add more external API integrations.
- Support multiple document formats and knowledge sources.
- Implement hybrid search using dense and sparse retrieval.
- Add reranking to improve retrieval relevance.
- Introduce conversation memory.
- Add authentication and deployment support.
- Extend the system with additional tools and MCP integrations.

## Author

**Samsul Alam**

GitHub: https://github.com/Samsul7718

---

*MultiSource RAG — Connecting multiple knowledge sources to deliver intelligent, context-aware answers.*
