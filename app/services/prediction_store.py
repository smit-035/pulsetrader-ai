from app.database import get_db_connection

def save_prediction(symbol, direction, confidence):
    # 🔒 Force Python native types
    symbol = str(symbol)
    direction = str(direction)
    confidence = float(confidence)

    conn = get_db_connection()
    cur = conn.cursor()

    query = """
        INSERT INTO prediction_results (symbol, direction, confidence)
        VALUES (%s, %s, %s)
    """

    cur.execute(query, (symbol, direction, confidence))
    conn.commit()

    cur.close()
    conn.close()
