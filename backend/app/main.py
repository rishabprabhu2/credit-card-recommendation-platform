from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.models import RecommendationRequest, FeedbackRequest
from app.data import CREDIT_CARDS, PROFILES, FEEDBACK
from app.recommender import recommend_cards
from app.analytics import calculate_kpis

app = FastAPI(title="AI Credit Card Recommendation Platform")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"message": "AI Credit Card Recommendation Platform API"}

@app.get("/cards")
def get_cards():
    return CREDIT_CARDS

@app.get("/profiles")
def get_profiles(limit: int = 20):
    return PROFILES[:limit]

@app.post("/recommend")
def recommend(request: RecommendationRequest):
    profile = request.profile.model_dump()
    return {"user_id": profile["user_id"], "recommendations": recommend_cards(profile)}

@app.post("/feedback")
def submit_feedback(request: FeedbackRequest):
    feedback = request.model_dump()
    FEEDBACK.append(feedback)
    return {"message": "Feedback submitted", "feedback_count": len(FEEDBACK)}

@app.get("/analytics")
def analytics():
    return calculate_kpis()
