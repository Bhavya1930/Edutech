from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional

app = FastAPI()

class LearningData(BaseModel):
    user_id: int
    topic: str
    time_spent: int
    quiz_score: int
    preference: str
    feedback: Optional[str] = None
    rating: int

class FeedbackData(BaseModel):
    feedback: str

fake_db = {
    "learning_data": [],
    "feedbacks": [],
    "recommendations": {
        1: ["Algebra", "Calculus", "Geometry"],
        2: ["Trigonometry", "Statistics"]
    }
}

@app.post("/submit")
async def submit_learning_data(data: LearningData):
    fake_db["learning_data"].append(data.dict())
    return {"message": "Learning data submitted successfully"}

@app.post("/feedback")
async def analyze_feedback(feedback: FeedbackData):
    # Dummy sentiment analysis placeholder
    text = feedback.feedback.lower()
    if "good" in text or "excellent" in text:
        sentiment = "Positive"
    elif "bad" in text or "poor" in text:
        sentiment = "Negative"
    else:
        sentiment = "Neutral"
    return {"Feedback": f"Sentiment analysis: {sentiment}"}

@app.get("/get_recommend/{user_id}")
async def get_recommendation(user_id: int):
    recs = fake_db["recommendations"].get(user_id, ["No recommendations found"])
    return {"recommend": recs}
