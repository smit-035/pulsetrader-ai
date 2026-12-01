import joblib
from datetime import datetime

from ml.data_loader import load_live_data
from ml.feature_engineering import create_features
from app.services.prediction_store import save_prediction


def predict_symbol(symbol: str):
    symbol = symbol.upper()

    # Load model
    model = joblib.load(f"ml/models/{symbol.lower()}_model.pkl")

    # Load live data
    df = load_live_data(symbol)
    df.rename(columns={"price": "Close"}, inplace=True)

    df, FEATURES = create_features(df)

    if df.empty:
        return {"error": "Not enough data to make prediction"}

    latest = df[FEATURES].iloc[-1:]

    prediction = model.predict(latest)[0]
    proba = model.predict_proba(latest)[0]

    direction = "UP" if prediction == 1 else "DOWN"
    confidence = float(proba[prediction] * 100)

    # Save to DB
    save_prediction(symbol, direction, confidence)

    return {
        "symbol": symbol,
        "direction": direction,
        "confidence": round(confidence, 2),
        "timestamp": datetime.utcnow().isoformat()
    }
