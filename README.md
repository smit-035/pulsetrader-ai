# 📈 Market Trend Prediction Platform

An end-to-end **market data aggregation and trend prediction system** built using Machine Learning, FastAPI, PostgreSQL, and Streamlit.

This project predicts **UP / DOWN market trends with confidence scores**, stores predictions, exposes them via REST APIs, and visualizes both **live predictions** and **model performance**.

---

## 🚀 Features

- 📊 Market data ingestion (Crypto & Stocks)
- 🧠 Machine Learning–based trend prediction
- 🔐 Confidence scoring using `predict_proba`
- 🗄️ PostgreSQL for persistent storage
- 🌐 REST APIs using FastAPI
- 📈 Interactive Streamlit dashboard
- 📉 Training dataset evaluation with confusion matrix & signal plots

---

## 🧱 Tech Stack

- **Language:** Python  
- **Machine Learning:** scikit-learn  
- **Backend:** FastAPI  
- **Database:** PostgreSQL  
- **Visualization:** Streamlit, Matplotlib, Seaborn  
- **Version Control:** Git & GitHub  

---

## 📂 Project Structure
market-trend-platform/
│
├── app/ # Backend services & APIs
├── ml/ # ML models, training & prediction
├── dashboard/ # Streamlit dashboard
├── scripts/ # Data ingestion & schedulers
├── .gitignore
├── README.md
└── requirements.txt


---

## 🔄 Workflow Overview

1. **Data Ingestion**
   - Fetches market data (Bitcoin, Ethereum, IBM)
   - Stores clean price data in PostgreSQL

2. **Feature Engineering**
   - Returns, moving averages, volatility
   - Binary target: UP / DOWN

3. **Model Training**
   - Random Forest classifier
   - Time-series split (no shuffle)

4. **Live Prediction**
   - Predicts market direction
   - Calculates confidence score
   - Stores predictions in DB

5. **API Layer**
   - REST endpoint: `/api/predict/{symbol}`

6. **Dashboard**
   - Live predictions & confidence trends
   - Training accuracy & confusion matrix
   - Price chart with UP/DOWN signals

---

## 🧪 Model Evaluation

- Accuracy score on test data
- Confusion Matrix
- Price vs Prediction signal visualization

---

## ▶️ How to Run Locally

### 1️⃣ Install dependencies

```bash
pip install -r requirements.txt

2️⃣ Start FastAPI server :-
uvicorn app.main:app --reload

3️⃣ Run Streamlit dashboard :-
streamlit run dashboard/app.py

📌 Example API Response
GET /api/predict/BITCOIN - 
json
{
  "symbol": "BITCOIN",
  "direction": "DOWN",
  "confidence": 51.14,
  "timestamp": "2025-01-10T12:30:00"
}

🎯 Key Learnings
End-to-end ML system design

Feature engineering for time-series data

ML inference with confidence scoring

Database integration with ML pipelines

Monitoring ML systems using dashboards


👤 Author
Smit Makavana
GitHub: https://github.com/smit-035