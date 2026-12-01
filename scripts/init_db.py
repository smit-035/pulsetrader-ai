import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from app.database import get_db_connection

def create_tables():
    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS market_data (
            id SERIAL PRIMARY KEY,
            symbol VARCHAR(50) NOT NULL,
            price NUMERIC NOT NULL,
            volume NUMERIC,
            market_type VARCHAR(20),
            recorded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS prediction_results (
            id SERIAL PRIMARY KEY,
            symbol VARCHAR(50) NOT NULL,
            direction VARCHAR(10) NOT NULL,
            confidence NUMERIC NOT NULL,
            predicted_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS trend_insights (
            id SERIAL PRIMARY KEY,
            symbol VARCHAR(50) NOT NULL,
            trend VARCHAR(20) NOT NULL,
            confidence VARCHAR(20) NOT NULL,
            time_window VARCHAR(20) NOT NULL,
            generated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
    """)

    conn.commit()
    cur.close()
    conn.close()
    print("✅ Database tables created successfully.")

if __name__ == "__main__":
    create_tables()
