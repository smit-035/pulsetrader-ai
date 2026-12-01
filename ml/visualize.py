import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import confusion_matrix

from ml.feature_engineering import create_features


def visualize_asset(symbol, csv_path):
    print(f"\n📊 Visualizing {symbol}")

    # ----------------------------
    # Load historical data
    # ----------------------------
    df = pd.read_csv(csv_path)
    df = df.tail(2000)  # limit for clean visualization

    # Normalize price column
    df.rename(columns={
        "close": "Close",
        "Price": "Close",
        "Value": "Close"
    }, inplace=True)

    # Feature engineering
    df, FEATURES = create_features(df)

    X = df[FEATURES]
    y = df["target"]

    # Time-series split
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.3, shuffle=False
    )

    # Train model
    model = RandomForestClassifier(
        n_estimators=200,
        max_depth=10,
        random_state=42
    )
    model.fit(X_train, y_train)

    preds = model.predict(X_test)

    # ============================
    # 1️⃣ CONFUSION MATRIX
    # ============================
    cm = confusion_matrix(y_test, preds)

    plt.figure(figsize=(4, 3))
    sns.heatmap(
        cm,
        annot=True,
        fmt="d",
        cmap="Blues",
        xticklabels=["DOWN", "UP"],
        yticklabels=["DOWN", "UP"]
    )
    plt.title(f"{symbol} — Confusion Matrix")
    plt.xlabel("Predicted")
    plt.ylabel("Actual")
    plt.tight_layout()
    plt.show()

    # ============================
    # 2️⃣ PRICE + PREDICTION MARKERS
    # ============================
    price_test = df["Close"].iloc[-len(y_test):].reset_index(drop=True)

    plt.figure(figsize=(12, 4))
    plt.plot(price_test.values, label="Price", color="black")

    up_idx = preds == 1
    down_idx = preds == 0

    plt.scatter(
        price_test.index[up_idx],
        price_test[up_idx],
        color="green",
        label="Predicted UP",
        marker="^"
    )

    plt.scatter(
        price_test.index[down_idx],
        price_test[down_idx],
        color="red",
        label="Predicted DOWN",
        marker="v"
    )

    plt.title(f"{symbol} — Price with Prediction Signals")
    plt.xlabel("Time Index")
    plt.ylabel("Price")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show()


# ============================
# Visualize assets one by one
# ============================
visualize_asset("BITCOIN", "ml/datasets/btc_historical.csv")
visualize_asset("ETHEREUM", "ml/datasets/eth_historical.csv")
visualize_asset("IBM", "ml/datasets/ibm_historical.csv")
