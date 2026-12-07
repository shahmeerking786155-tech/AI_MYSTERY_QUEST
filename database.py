import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).with_name("mystery_quest.db")

def init_db():
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("""CREATE TABLE IF NOT EXISTS history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            case_title TEXT NOT NULL,
            score INTEGER NOT NULL,
            result TEXT NOT NULL,
            played_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )""")

def save_result(case_title, score, result):
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("INSERT INTO history (case_title, score, result) VALUES (?, ?, ?)",
                     (case_title, int(score), result))

def get_history():
    with sqlite3.connect(DB_PATH) as conn:
        conn.row_factory = sqlite3.Row
        return conn.execute("SELECT * FROM history ORDER BY id DESC LIMIT 30").fetchall()
