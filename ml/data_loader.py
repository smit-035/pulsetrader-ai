import pandas as pd
from app.database import get_db_connection

def load_live_data(symbol):
    conn = get_db_connection()

    query = """
        SELECT price, recorded_at
        FROM market_data
        WHERE symbol = %s
        ORDER BY recorded_at
    """

    df = pd.read_sql(query, conn, params=(symbol,))
    conn.close()

    df.rename(columns={"price": "Close"}, inplace=True)
    return df
