import pandas as pd
from app.database import get_db_connection

def predict_next_price(symbol: str):
    conn = get_db_connection()

    query = """
        SELECT price, recorded_at
        FROM market_data
        WHERE symbol = %s
        ORDER BY recorded_at
    """
    df = pd.read_sql(query, conn, params=(symbol,))
    conn.close()

    if len(df) < 3:
        return None

    df["ma"] = df["price"].rolling(window=3).mean()

    latest_ma = df.iloc[-1]["ma"]
    last_price = df.iloc[-1]["price"]

    direction = "UP" if latest_ma > last_price else "DOWN"

    return {
        "symbol": symbol,
        "predicted_direction": direction,
        "method": "moving_average",
        "confidence": "LOW"
    }
