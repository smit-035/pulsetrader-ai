from app.database import get_db_connection
import pandas as pd
conn = get_db_connection()
df = pd.read_sql("SELECT * FROM market_data WHERE symbol='IBM'", conn)
print(f"IBM Rows: {len(df)}")
print(df)
conn.close()
