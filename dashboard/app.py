# -------------------------------------------------
# Fix project import path (IMPORTANT)
# -------------------------------------------------
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

# -------------------------------------------------
# Imports
# -------------------------------------------------
import streamlit as st
import pandas as pd
import psycopg2
import warnings

import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, confusion_matrix
from sklearn.ensemble import RandomForestClassifier

from ml.feature_engineering import create_features

# -------------------------------------------------
# Suppress harmless warnings
# -------------------------------------------------
warnings.filterwarnings("ignore", category=UserWarning)

# -------------------------------------------------
# Dataset mapping (training evaluation)
# -------------------------------------------------
DATASETS = {
    "BITCOIN": "ml/datasets/btc_historical.csv",
    "ETHEREUM": "ml/datasets/eth_historical.csv",
    "IBM": "ml/datasets/ibm_historical.csv",
}

# -------------------------------------------------
# Page config
# -------------------------------------------------
st.set_page_config(
    page_title="Market Trend Dashboard",
    layout="wide"
)

st.title("📈 Market Trend Prediction Dashboard")

# -------------------------------------------------
# Database connection
# -------------------------------------------------
def get_db_connection():
    return psycopg2.connect(
        host="localhost",
        port=5432,
        database="market_trends",
        user="postgres",
        password="1234"
    )

# -------------------------------------------------
# Offline model evaluation (training dataset)
# -------------------------------------------------
def evaluate_model(symbol):
    df = pd.read_csv(DATASETS[symbol])
    df = df.tail(30000)

    # Normalize column names
    df.rename(columns={
        "close": "Close",
        "Price": "Close",
        "Value": "Close"
    }, inplace=True)

    df, FEATURES = create_features(df)

    X = df[FEATURES]
    y = df["target"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.3, shuffle=False
    )

    model = RandomForestClassifier(
        n_estimators=200,
        max_depth=10,
        random_state=42
    )
    model.fit(X_train, y_train)

    preds = model.predict(X_test)
    acc = accuracy_score(y_test, preds)
    cm = confusion_matrix(y_test, preds)

    # Align prices with test set
    price_test = df["Close"].iloc[-len(y_test):].reset_index(drop=True)

    return acc, cm, price_test, preds

# =================================================
# 🔴 LIVE PREDICTION SECTION
# =================================================
st.sidebar.header("🔴 Live Prediction")
symbol = st.sidebar.selectbox(
    "Select Asset",
    ["BITCOIN", "ETHEREUM", "IBM"]
)

# -------------------------------------------------
# Load prediction history from DB
# -------------------------------------------------
try:
    conn = get_db_connection()

    query = """
        SELECT symbol, direction, confidence, predicted_at
        FROM prediction_results
        WHERE symbol = %s
        ORDER BY predicted_at DESC
        LIMIT 50
    """

    df = pd.read_sql(query, conn, params=(symbol,))
    conn.close()

except Exception as e:
    st.error("Database connection failed.")
    st.stop()

# -------------------------------------------------
# Latest Prediction
# -------------------------------------------------
st.subheader(f"🔮 Latest Prediction — {symbol}")

if not df.empty:
    latest = df.iloc[0]

    col1, col2, col3 = st.columns(3)
    col1.metric("Direction", latest["direction"])
    col2.metric("Confidence (%)", f"{latest['confidence']:.2f}")
    col3.metric("Timestamp", str(latest["predicted_at"]))
else:
    st.warning("No predictions available yet.")

# -------------------------------------------------
# Prediction History
# -------------------------------------------------
st.subheader("📜 Prediction History")
st.dataframe(df, use_container_width=True)

# -------------------------------------------------
# Confidence Trend
# -------------------------------------------------
st.subheader("📊 Confidence Trend")

if not df.empty:
    chart_df = df.sort_values("predicted_at")
    st.line_chart(
        chart_df.set_index("predicted_at")["confidence"]
    )

# =================================================
# 🧪 TRAINING DATASET EVALUATION SECTION
# =================================================
st.divider()
st.header("🧪 Model Performance on Training Dataset")

eval_symbol = st.selectbox(
    "Select asset for training evaluation",
    ["BITCOIN", "ETHEREUM", "IBM"],
    key="eval"
)

accuracy, cm, price_test, preds = evaluate_model(eval_symbol)

# ----------------------------
# Accuracy
# ----------------------------
st.subheader(f"Accuracy — {eval_symbol}")
st.metric("Test Accuracy", f"{accuracy:.2f}")

# ----------------------------
# Confusion Matrix
# ----------------------------
st.subheader("Confusion Matrix")

fig1, ax1 = plt.subplots()
sns.heatmap(
    cm,
    annot=True,
    fmt="d",
    cmap="Blues",
    xticklabels=["DOWN", "UP"],
    yticklabels=["DOWN", "UP"],
    ax=ax1
)
ax1.set_xlabel("Predicted")
ax1.set_ylabel("Actual")
st.pyplot(fig1)

# ----------------------------
# Price + UP/DOWN Predictions
# ----------------------------
st.subheader("Price with UP / DOWN Predictions")

fig2, ax2 = plt.subplots(figsize=(12, 4))

ax2.plot(price_test.values, label="Price", color="black")

up_idx = preds == 1
down_idx = preds == 0

ax2.scatter(
    price_test.index[up_idx],
    price_test[up_idx],
    color="green",
    marker="^",
    label="Predicted UP"
)

ax2.scatter(
    price_test.index[down_idx],
    price_test[down_idx],
    color="red",
    marker="v",
    label="Predicted DOWN"
)

ax2.set_title(f"{eval_symbol} — Price with Prediction Signals")
ax2.set_xlabel("Time Index")
ax2.set_ylabel("Price")
ax2.legend()
ax2.grid(True)

st.pyplot(fig2)
