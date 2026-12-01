import requests
from app.config import os

API_KEY = os.getenv("STOCK_API_KEY")

def fetch_stock_data(symbol="IBM"):
    url = "https://www.alphavantage.co/query"
    params = {
        "function": "GLOBAL_QUOTE",
        "symbol": symbol,
        "apikey": API_KEY
    }

    response = requests.get(url, params=params)
    data = response.json()

    quote = data.get("Global Quote", {})

    if not quote:
        return None

    return {
        "symbol": symbol,
        "price": float(quote["05. price"]),
        "volume": float(quote["06. volume"]),
        "market_type": "stock"
    }
