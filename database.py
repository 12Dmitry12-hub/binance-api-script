import sqlite3
from contextlib import contextmanager
from config import DB_PATH


@contextmanager
def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
        conn.commit()
    finally:
        conn.close()


def init_db():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS prices (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                symbol TEXT NOT NULL,
                price REAL NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        conn.execute("""
            CREATE TABLE IF NOT EXISTS top_coins (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                symbol TEXT NOT NULL,
                price REAL NOT NULL,
                volume REAL NOT NULL,
                change_24h REAL NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)


def save_price(symbol: str, price: float):
    with get_connection() as conn:
        conn.execute(
            "INSERT INTO prices (symbol, price) VALUES (?, ?)",
            (symbol, price)
        )


def save_top_coins(coins: list):
    with get_connection() as conn:
        for coin in coins:
            conn.execute(
                "INSERT INTO top_coins (symbol, price, volume, change_24h) VALUES (?, ?, ?, ?)",
                (coin["symbol"], coin["price"], coin["volume"], coin["change_24h"])
            )


def get_price_history(symbol: str) -> list:
    with get_connection() as conn:
        return conn.execute(
            "SELECT * FROM prices WHERE symbol = ? ORDER BY created_at DESC LIMIT 10",
            (symbol,)
        ).fetchall()