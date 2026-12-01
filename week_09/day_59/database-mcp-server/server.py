import sqlite3
from pathlib import Path
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Company Database MCP Server")

DB_PATH = Path(__file__).resolve().parent / "company.db"

@mcp.tool()
def list_tables() -> list[str]:
    """List all available tables in the company database."""

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT name
        FROM sqlite_master
        WHERE type = 'table'
        AND name NOT LIKE 'sqlite_%'
    """)

    tables = [row[0] for row in cursor.fetchall()]
    conn.close()

    return tables


@mcp.tool()
def query_database(sql: str) -> list[dict]:
    """Execute a read-only SELECT query on the company database."""

    sql = sql.strip()

    if not sql.lower().startswith(("select", "with")):
        return [{"error": "Only SELECT queries are allowed."}]

    conn = sqlite3.connect(f"file:{DB_PATH}?mode=ro", uri=True)
    conn.row_factory = sqlite3.Row

    try:
        cursor = conn.execute(sql)
        results = [dict(row) for row in cursor.fetchall()]
        return results
    except sqlite3.Error as e:
        return [{"error": str(e)}]
    finally:
        conn.close()


if __name__ == "__main__":
    mcp.run(transport="stdio")