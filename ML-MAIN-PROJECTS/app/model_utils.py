import joblib
import os

# Load model from models folder
MODEL_PATH = os.path.join("models", "model.pkl")

try:
    model = joblib.load(MODEL_PATH)
    print(f"📂 Model loaded from: {MODEL_PATH}")
except Exception as e:
    print(f"❌ Error loading model: {e}")
    model = None
