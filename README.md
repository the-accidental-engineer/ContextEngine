# 🧠 ContextEngine

A modular, production-oriented Applied AI & Agentic Engineering workbench built with Python and Google GenAI, demonstrating deterministic LLM pipelines, Pydantic structured outputs, tool-calling agents, and RAG architectures.

## ✨ Features

* **Deterministic LLM Pipelines:** Configures system instructions, temperature controls, token usage tracking, and multi-model fallback routing (`gemini-3.5-flash-lite` -> `gemini-3.5-flash` -> `gemini-2.5-pro`) for production reliability.
* **Real-Time Token Streaming:** Implements Server-Sent Events (SSE) style chunk streaming to minimize Time To First Token (TTFT) in interactive workflows.
* **Strict Schema Enforcement:** Uses **Pydantic** models (`BaseModel`) to guarantee type-safe, validated JSON outputs from unstructured logs and text.
* **Autonomous Tool Calling:** Equips LLMs with local Python functions and docstrings to inspect system state, query data, and execute multi-step workflows.
* **Retrieval-Augmented Generation (RAG):** *(In Progress)* Integrates vector embeddings and semantic search with **Qdrant** for grounded document Q&A.

## 🛠️ Tech Stack

* **Language:** Python 3.12+
* **Package & Environment Manager:** `uv` (`pyproject.toml` / `uv.lock`)
* **LLM SDK:** Google GenAI (`google-genai`)
* **Data Validation:** Pydantic v2 (`pydantic`)
* **Configuration & Secrets:** `python-dotenv` (`.env`)
* **Vector Database:** Qdrant Cloud *(Upcoming)*

## 📁 Project Structure

    ContextEngine/
    ├── 01-llm-foundations/
    │   ├── 01_first_llm_call.py       # Basic GenAI client setup, system roles & token metrics
    │   ├── 02_streaming.py            # Real-time chunk streaming for low-latency responses
    │   └── 03_structured_output.py    # Pydantic JSON schema enforcement & model fallback routing
    ├── 02-tool-calling/               # Function calling & autonomous agent loops (Upcoming)
    ├── 03-rag-systems/                # Embeddings, chunking & Qdrant vector search (Upcoming)
    ├── .env                           # Local API keys (ignored by Git)
    ├── .gitignore                     # Git ignore rules
    ├── pyproject.toml                 # Project metadata & dependencies
    └── uv.lock                        # Deterministic dependency lockfile

## 🚀 Getting Started

1. **Prerequisites:**
   * Python 3.12 or higher installed on your machine
   * `uv` package manager (`brew install uv` or `pip install uv`)
   * A free API key from [Google AI Studio](https://google.com)

2. **Clone the repository:**

       git clone https://github.com

3. **Navigate to the project directory:**

       cd ContextEngine

4. **Install dependencies:**

       uv sync

5. **Configure Environment Variables:**
   * Create a `.env` file in the root directory and add your Gemini API key:

         GEMINI_API_KEY=your_google_ai_studio_api_key

6. **Run an example module:**

       uv run 01-llm-foundations/03_structured_output.py
