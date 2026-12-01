import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

from ml.feature_engineering import create_features

ASSETS = {
    "BITCOIN": "ml/datasets/btc_historical.csv",
    "ETHEREUM": "ml/datasets/eth_historical.csv",
    "IBM": "ml/datasets/ibm_historical.csv"
}

for symbol, path in ASSETS.items():
    print(f"\n🔁 Training model for {symbol}")

    df = pd.read_csv(path)
    df = df.tail(50000)  # safe for local PC

    # Normalize column name
    if "Close" not in df.columns:
        df.rename(columns={"close": "Close"}, inplace=True)

    df, FEATURES = create_features(df)

    X = df[FEATURES]
    y = df["target"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, shuffle=False
    )

    model = RandomForestClassifier(
        n_estimators=200,
        max_depth=10,
        random_state=42
    )
    model.fit(X_train, y_train)

    acc = accuracy_score(y_test, model.predict(X_test))
    joblib.dump(model, f"ml/models/{symbol.lower()}_model.pkl")

    print(f"✅ {symbol} model trained | Accuracy: {acc:.2f}")
