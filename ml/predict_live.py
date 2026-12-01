from app.services.prediction_store import save_prediction
import joblib

from ml.data_loader import load_live_data
from ml.feature_engineering import create_features

ASSETS = ["BITCOIN", "ETHEREUM", "IBM"]

for symbol in ASSETS:
    print(f"\n📊 Live prediction for {symbol}")

    # Load trained model
    model = joblib.load(f"ml/models/{symbol.lower()}_model.pkl")

    # Load live data from DB
    df = load_live_data(symbol)
    df.rename(columns={"price": "Close"}, inplace=True)

    # Feature engineering
    df, FEATURES = create_features(df)

    if df.empty:
        print("⚠️ Not enough live data to predict")
        continue

    latest = df[FEATURES].iloc[-1:]

    # 🔮 Prediction
    prediction = model.predict(latest)[0]
    probability = model.predict_proba(latest)[0]

    direction = "UP" if prediction == 1 else "DOWN"
    confidence = probability[prediction] * 100
    confidence = float(confidence)


    print(f"📈 Predicted direction: {direction}")
    print(f"🔐 Confidence: {confidence:.2f}%")

    # ✅ SAVE EACH prediction
    save_prediction(symbol, direction, confidence)
