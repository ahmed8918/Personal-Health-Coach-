from app.compressor import compress_health_data
from app.gemini_agent import call_gemini
from typing import Optional

def generate_health_plan(
    age: int,
    gender: str,
    medical_history: str,
    lifestyle: str,
    api_key: Optional[str] = None
) -> str:
    compressed_data = compress_health_data(medical_history, lifestyle)

    prompt = f"""
    You are a professional personal health coach.

    User Profile:
    Age: {age}
    Gender: {gender}

    Health Data:
    {compressed_data}

    Provide:
    1. Short health summary
    2. Diet recommendations
    3. Exercise suggestions
    4. Lifestyle improvements
    """

    return call_gemini(prompt, api_key=api_key)
