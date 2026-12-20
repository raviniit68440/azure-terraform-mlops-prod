from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Azure MLOps Inference API", version="1.0.0")

class PredictRequest(BaseModel):
    features: list[float]

@app.get("/health")
def health():
    return {"status": "healthy", "domain": "mlops"}

@app.post("/api/v1/predict")
def predict(req: PredictRequest):
    score = sum(req.features) / max(len(req.features), 1)
    return {"prediction": round(score, 4), "model_version": "v1.0.0"}
