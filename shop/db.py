"""SQLite persistence (parameterised queries only)."""
from __future__ import annotations

import sqlite3

SCHEMA = """
CREATE TABLE IF NOT EXISTS orders (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    email TEXT NOT NULL,
    total TEXT NOT NULL
)
"""


def connect(path: str = ":memory:") -> sqlite3.Connection:
    conn = sqlite3.connect(path, check_same_thread=False)
    conn.execute(SCHEMA)
    return conn


def save_order(conn: sqlite3.Connection, email: str, total: str) -> int:
    cur = conn.execute("INSERT INTO orders (email, total) VALUES (?, ?)", (email, total))
    conn.commit()
    return int(cur.lastrowid)


def get_order(conn: sqlite3.Connection, order_id: int) -> dict | None:
    row = conn.execute("SELECT id, email, total FROM orders WHERE id = ?",
                       (order_id,)).fetchone()
    if row is None:
        return None
    return {"id": row[0], "email": row[1], "total": row[2]}
