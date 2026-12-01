import os
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

os.makedirs("ml/datasets", exist_ok=True)

def generate_dummy_data(filename, start_price, volatility):
    np.random.seed(42)
    days = 1000
    dates = [datetime.now() - timedelta(days=i) for i in range(days)]
    dates.reverse()

    # Generate random walk
    returns = np.random.normal(loc=0.0005, scale=volatility, size=days)
    price = [start_price]
    for r in returns[1:]:
        price.append(price[-1] * (1 + r))

    df = pd.DataFrame({
        "date": dates,
        "Close": price
    })
    
    df.to_csv(f"ml/datasets/{filename}", index=False)
    print(f"Generated {filename}")

generate_dummy_data("btc_historical.csv", start_price=60000, volatility=0.03)
generate_dummy_data("eth_historical.csv", start_price=3000, volatility=0.04)
generate_dummy_data("ibm_historical.csv", start_price=150, volatility=0.015)
