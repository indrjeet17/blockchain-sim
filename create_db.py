import sqlite3

DB_PATH = "users.db"


def ensure_db():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        password_hash TEXT NOT NULL,
        role TEXT NOT NULL DEFAULT 'user',
        display_name TEXT
    )
    """)
    conn.commit()
    conn.close()


if __name__ == "__main__":
    ensure_db()
    print("Initialized users.db (table created if missing)")
