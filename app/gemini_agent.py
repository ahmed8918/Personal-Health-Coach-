import google.generativeai as genai
from app.config import GEMINI_API_KEY

# Initialize with default API key
genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel("gemini-1.5-flash")

def configure_api_key(api_key: str) -> None:
    """Configure Google API key"""
    if not api_key:
        raise ValueError("API key cannot be empty")
    genai.configure(api_key=api_key)
    global model
    model = genai.GenerativeModel("gemini-1.5-flash")

def call_gemini(prompt: str, api_key: str = None) -> str:
    """Call Gemini API with optional API key override"""
    try:
        if api_key:
            configure_api_key(api_key)
        
        response = model.generate_content(
            prompt,
            generation_config={
                "temperature": 0.4,
                "max_output_tokens": 500
            }
        )
        return response.text
    except Exception as e:
        raise RuntimeError(f"Gemini API error: {str(e)}")
