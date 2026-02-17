from fastapi import FastAPI
from app.schemas import HealthInput, HealthResponse
from app.recommender import generate_health_plan

app = FastAPI(title="Personal Health Coach – Gemini AI")

@app.get("/")
def root():
    return {"status": "Personal Health Coach Gemini API running 🚀"}

@app.post("/health/coach", response_model=HealthResponse)
def health_coach(data: HealthInput):
    result = generate_health_plan(
        data.age,
        data.gender,
        data.medical_history,
        data.lifestyle,
        api_key=data.AIzaSyAkonHwqVuJeQneeZZHgdE6COog0jm1pDo
    )

    return {
        "health_summary": "Personalized Health Guidance",
        "recommendations": result
    }
