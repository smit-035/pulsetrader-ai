import sys
import os

# Add project root to Python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from app.services.crypto_fetcher import fetch_crypto_data
from app.services.stock_fetcher import fetch_stock_data
from app.services.data_inserter import insert_market_data

# Fetch crypto data
crypto_data = fetch_crypto_data()
insert_market_data(crypto_data)

# Fetch stock data
stock_data = fetch_stock_data("IBM")
if stock_data:
    insert_market_data([stock_data])

print("✅ Crypto & Stock data inserted successfully")
