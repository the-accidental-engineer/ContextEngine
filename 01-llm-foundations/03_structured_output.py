import os
from dotenv import load_dotenv
from pydantic import BaseModel, Field
from google import genai
from google.genai import types
from google.genai.errors import ServerError, ClientError

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

class IncidentAnalysis(BaseModel):
    severity: str = Field(description="P1, P2, or P3")
    root_cause: str = Field(description="Concise technical root cause")
    affected_service: str = Field(description="Name of the microservice")
    recommended_fix: str = Field(description="Actionable fix for the engineer")
    confidence_score: float = Field(ge=0.0, le=1.0, description="Confidence between 0 and 1")

raw_log = """
2027-01-01 00:15:12 ERROR [payment-gateway-service] HikariPool-1 - Connection is not available,
request timed out after 30000ms. Active connections: 50/50, Threads awaiting connection: 142.
"""

# Production Pattern: Primary model + Fallback models
MODELS = ["gemini-3.5-flash-lite", "gemini-3.5-flash", "gemini-2.5-pro"]

response = None
for model_name in MODELS:
    try:
        print(f"Trying model: {model_name}...")
        response = client.models.generate_content(
            model=model_name,
            contents=f"Analyze this production log and extract incident details:\n{raw_log}",
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                response_schema=IncidentAnalysis,
                temperature=0.1,
            ),
        )
        break
    except (ServerError, ClientError) as e:
        print(f"Model {model_name} failed ({e.code}), falling back...")

if response:
    incident: IncidentAnalysis = response.parsed # type: ignore
    print(f"\nSeverity: {incident.severity}")
    print(f"Service:  {incident.affected_service}")
    print(f"Cause:    {incident.root_cause}")
    print(f"Fix:      {incident.recommended_fix}")
    print(f"\nRaw JSON:\n{response.text}")
