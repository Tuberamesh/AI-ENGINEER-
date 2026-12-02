from mcp.server.fastmcp import FastMCP

from server.database import list_tables, query_database

mcp = FastMCP("Database MCP Server")


@mcp.tool()
def get_tables() -> list[str]:
    """Get all available tables in the company database."""
    return list_tables()


@mcp.tool()
def read_query(sql: str) -> list[dict]:
    """Execute a read-only SQL SELECT query on the company database."""
    return query_database(sql)


if __name__ == "__main__":
    mcp.run(transport="stdio")