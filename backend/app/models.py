from pydantic import BaseModel
from typing import Dict, List, Optional

class SpendingProfile(BaseModel):
    user_id: int
    groceries: float
    dining: float
    travel: float
    gas: float
    online_shopping: float
    rent: float
    credit_score: int
    annual_income: float
    travel_frequency: int
    goal: str

class RecommendationRequest(BaseModel):
    profile: SpendingProfile

class CardRecommendation(BaseModel):
    card_name: str
    issuer: str
    score: float
    estimated_annual_value: float
    reasons: List[str]

class FeedbackRequest(BaseModel):
    user_id: int
    selected_card: str
    recommended_card: str
    rating: int
    clicked_apply: bool
    feedback_text: Optional[str] = None
