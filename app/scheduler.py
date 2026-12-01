from apscheduler.schedulers.background import BackgroundScheduler
from app.services.crypto_fetcher import fetch_crypto_data
from app.services.stock_fetcher import fetch_stock_data
from app.services.data_inserter import insert_market_data
from app.analysis.save_trends import save_trends

def run_pipeline():
    # Fetch crypto data
    crypto_data = fetch_crypto_data()
    insert_market_data(crypto_data)

    # Fetch stock data
    stock_data = fetch_stock_data("IBM")
    if stock_data:
        insert_market_data([stock_data])

    # Run trend analysis
    save_trends()

    print("✅ Automated pipeline executed")

def start_scheduler():
    scheduler = BackgroundScheduler()
    scheduler.add_job(run_pipeline, "interval", minutes=30)
    scheduler.start()
