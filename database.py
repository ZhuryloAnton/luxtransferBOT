import os
import sqlite3

os.makedirs("/app/data", exist_ok=True)
conn = sqlite3.connect("/app/data/taxi.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS logs(
    id INTEGER PRIMARY KEY,
    time TEXT,
    demand TEXT
)
""")

conn.commit()


def log_demand(time: str, demand: str):
    cursor.execute("INSERT INTO logs (time, demand) VALUES (?, ?)", (time, demand))
    conn.commit()


def get_recent_logs(limit: int = 10):
    cursor.execute("SELECT time, demand FROM logs ORDER BY id DESC LIMIT ?", (limit,))
    return cursor.fetchall()
