from fastapi import FastAPI
from fastapi import FastAPI
from schemas import PredictRequest, PredictResponse
from model import predict_price



app = FastAPI(title="Apartment Valuation API")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/predict", response_model=PredictResponse)
def predict(req: PredictRequest):
    price = predict_price(req.surface, req.rooms)
    return {"estimated_price": price}
