
import os
import time
import psycopg2
from flask import Flask

app = Flask(__name__)

def get_connection():
    return psycopg2.connect(
        host=os.getenv("DB_HOST", "db"),
        database=os.getenv("DB_NAME", "lab4db"),
        user=os.getenv("DB_USER", "student"),
        password=os.getenv("DB_PASSWORD", "studentpass")
    )

@app.route("/")
def home():
    for attempt in range(10):
        try:
            conn = get_connection()
            cur = conn.cursor()
            cur.execute("SELECT version();")
            result = cur.fetchone()[0]
            cur.close()
            conn.close()
            return f"<h1>Lab 4: Docker Compose</h1><p>PostgreSQL connected!</p><p>{result}</p>"
        except Exception:
            time.sleep(2)

    return "Database connection failed", 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
