🧠 ContextEngine

A modular, production-oriented Applied AI & Agentic Engineering workbench built with Python and Google GenAI, demonstrating deterministic LLM pipelines, Pydantic structured outputs, tool-calling agents, and RAG architectures.

✨ Features

• Deterministic LLM Pipelines: Configures system instructions, temperature controls, token usage tracking, and multi-model fallback routing (gemini-3.5-flash-lite -> gemini-3.5-flash -> gemini-2.5-pro) for production reliability.
• Real-Time Token Streaming: Implements Server-Sent Events (SSE) style chunk streaming to minimize Time To First Token (TTFT) in interactive workflows.
• Strict Schema Enforcement: Uses Pydantic models (BaseModel) to guarantee type-safe, validated JSON outputs from unstructured logs and text.
• Autonomous Tool Calling: Equips LLMs with local Python functions and docstrings to inspect system state, query data, and execute multi-step workflows.
• Retrieval-Augmented Generation (RAG): (In Progress) Integrates vector embeddings and semantic search with Qdrant for grounded document Q&A.

🛠️ Tech Stack

• Language: Python 3.12+
• Package & Environment Manager: uv (pyproject.toml / uv.lock)
• LLM SDK: Google GenAI (google-genai)
• Data Validation: Pydantic v2 (pydantic)
• Configuration & Secrets: python-dotenv (.env)
• Vector Database: Qdrant Cloud (Upcoming)

📁 Project Structure

Show Code
Download diagram SVG

🚀 Getting Started

1. Prerequisites:
	• Python 3.12 or higher installed on your machine
	• uv package manager (brew install uv or pip install uv)
	• A free API key from Google AI Studio
2. Clone the repository:bash
git clone https://github.com
Use code with caution.
3. Navigate to the project directory:bash
cd ContextEngine
Use code with caution.
4. Install dependencies:bash
uv sync
Use code with caution.
5. Configure Environment Variables:
	• Create a .env file in the root directory and add your Gemini API key:
env
GEMINI_API_KEY=your_google_ai_studio_api_key
Use code with caution.
6. Run an example module:bash
uv run 01-llm-foundations/03_structured_output.py
Use code with caution.
