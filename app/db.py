import sqlite3
import os

DB_PATH = os.getenv("DB_PATH", "./data/hr_ops.db")

def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row  # This allows us to access columns by name
    return conn

def fetch_open_requisitions():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM requisitions WHERE status = 'open'")
    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]

