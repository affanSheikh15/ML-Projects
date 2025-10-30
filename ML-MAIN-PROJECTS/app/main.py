from fastapi import FastAPI, HTTPException
from app.schemas import PredictionRequest, PredictionResponse
from fastapi.middleware.cors import CORSMiddleware
import joblib
import os
import pandas as pd

# ✅ FastAPI app
app = FastAPI(title="Freelancer Reliability API")

# ✅ CORS middleware (frontend access allow)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ✅ Load model
MODEL_PATH = os.path.join("models", "model.pkl")
if not os.path.exists(MODEL_PATH):
    raise RuntimeError("❌ model.pkl not found in models/")

model = joblib.load(MODEL_PATH)

@app.get("/")
def home():
    return {"message": "Freelancer Reliability API is running 🚀"}

@app.post("/predict", response_model=PredictionResponse)
def predict(request: PredictionRequest):
    try:
        input_df = pd.DataFrame([request.dict()])
        pred = model.predict(input_df)[0]
        return {"prediction": int(pred)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Prediction error: {str(e)}")
