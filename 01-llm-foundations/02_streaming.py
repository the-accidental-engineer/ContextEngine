import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

print("Streaming response:\n")
response_stream = client.models.generate_content_stream(
    model="gemini-3.5-flash-lite",
    contents="Give me a 4-step checklist for deploying a Spring Boot microservice to production."
)

for chunk in response_stream:
    print(chunk.text, end="", flush=True)
print("\n\n--- Stream Complete ---")
