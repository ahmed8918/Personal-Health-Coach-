from pydantic import BaseModel
from typing import Optional

class HealthInput(BaseModel):
    age: int
    gender: str
    medical_history: str
    lifestyle: str
    google_api_key: Optional[str] = None  # Optional API key override

class HealthResponse(BaseModel):
    health_summary: str
    recommendations: str
