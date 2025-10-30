from pydantic import BaseModel

class PredictionRequest(BaseModel):
    timeliness_score: float
    quality_score: float
    skill_count: int
    success_ratio_norm: float
    budget_usd: float
    client_rating: float
    project_category: str

class PredictionResponse(BaseModel):
    prediction: int
