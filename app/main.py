from fastapi import FastAPI, HTTPException, Request
import joblib
import numpy as np
import traceback
from pydantic import BaseModel
from typing import List

app = FastAPI(title="ICU Early Risk Predictor")

# Load model
try:
    model = joblib.load("model/icu_risk_model.pkl")
except Exception as e:
    print("Error loading model:", e)
    raise e

# Define request model
class PredictRequest(BaseModel):
    features: List[float]

@app.post("/predict")
async def predict(request: PredictRequest):
    try:
        features = np.array(request.features).reshape(1, -1)
        risk = model.predict_proba(features)[0][1]
        alert = bool(risk > 0.7)  # convert numpy.bool_ to native bool
        return {
            "risk_score": float(risk),
            "alert": alert,
            "type": "high" if alert else "normal"
        }
    except Exception as e:
        print("Error in prediction:")
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/")
async def root():
    return {"message": "ICU Early Risk Predictor API is running"}


@app.get("/health")
async def health():
    return {"status": "ok", "service": "icu-early-risk-predictor"}
