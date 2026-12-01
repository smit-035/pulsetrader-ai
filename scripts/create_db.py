import psycopg2
from app.config import DB_CONFIG

def create_db():
    conn = psycopg2.connect(
        host=DB_CONFIG["host"],
        port=DB_CONFIG["port"],
        database="postgres",
        user=DB_CONFIG["user"],
        password=DB_CONFIG["password"]
    )
    conn.autocommit = True
    cur = conn.cursor()
    cur.execute("CREATE DATABASE market_trends;")
    cur.close()
    conn.close()
    print("Database market_trends created.")

if __name__ == "__main__":
    create_db()
