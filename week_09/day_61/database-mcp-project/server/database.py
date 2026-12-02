import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent.parent / "data" / "sample.db"


def get_connection():
    return sqlite3.connect(
        f"file:{DB_PATH}?mode=ro",
        uri=True
    )


def list_tables():
    with get_connection() as conn:
        cursor = conn.cursor()

        cursor.execute("""
            SELECT name
            FROM sqlite_master
            WHERE type = 'table'
            AND name NOT LIKE 'sqlite_%'
        """)

        return [row[0] for row in cursor.fetchall()]


def query_database(sql: str):
    sql = sql.strip()

    if not sql.lower().startswith(("select", "with")):
        raise ValueError("Only SELECT queries are allowed.")

    with get_connection() as conn:
        conn.row_factory = sqlite3.Row

        cursor = conn.execute(sql)

        return [dict(row) for row in cursor.fetchall()]