from fastapi import APIRouter
from app.services.ml_predictor import predict_symbol

router = APIRouter()

@router.get("/predict/{symbol}")
def predict(symbol: str):
    return predict_symbol(symbol)
