# AI Multi-Tool Agent with RAG (LangGraph)

An AI assistant built using LangGraph that integrates multiple tools and a vector database for retrieval-augmented generation.

## Features

- LangGraph agent orchestration
- Retrieval Augmented Generation (RAG)
- FAISS vector database
- HuggingFace embeddings
- Multi-tool AI agent

## Integrated Tools

- Weather API (OpenWeather)
- Crypto prices (CoinGecko)
- NASA Astronomy API
- Local timezone service
- Vector database knowledge retrieval

## Architecture

User Query
    ↓
LangGraph Agent
    ↓
LLM (Groq Qwen)
    ↓
Tool Selection
    ↓
API / Vector DB
    ↓
Final Answer

## Setup

```bash
git clone <repo>
cd project
pip install -r requirements.txt
Create .env file:

OPENWEATHER_API_KEY=
GROQ_API_KEY=
NASA_API_KEY=

Run ingestion:

python ingest.py

Run agent:

python main.py