import sqlite3


def init_db():
    """Create usage.db with a requests table."""
    conn = sqlite3.connect("usage.db")
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS requests (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT DEFAULT CURRENT_TIMESTAMP,
            provider TEXT,
            model TEXT,
            input_tokens INTEGER,
            output_tokens INTEGER,
            source TEXT
        )
    """)
    conn.commit()
    return conn


def log_request(conn, provider, model, input_tokens, output_tokens, source):
    """Insert one row into the requests table."""
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO requests (provider, model, input_tokens, output_tokens, source)
        VALUES (?, ?, ?, ?, ?)
    """, (provider, model, input_tokens, output_tokens, source))
    conn.commit()

