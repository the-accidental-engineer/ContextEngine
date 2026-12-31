import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

# 1. Load GEMINI_API_KEY from .env
load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# 2. Make your first LLM API call
response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="Explain how an LLM API call differs from a traditional REST API call in 3 crisp bullet points.",
    config=types.GenerateContentConfig(
        system_instruction="You are a senior Java and AI architect. Keep answers practical.",
        temperature=0.3,
        max_output_tokens=300,
    ),
)

# 3. Print output & token metrics
print("--- AI Response ---")
print(response.text)

print("\n--- Token Usage ---")
print(
    f"Prompt: {response.usage_metadata.prompt_token_count} | "
    f"Completion: {response.usage_metadata.candidates_token_count} | "
    f"Total: {response.usage_metadata.total_token_count}"
)
