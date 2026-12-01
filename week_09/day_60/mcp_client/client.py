import asyncio
import json

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


server_params = StdioServerParameters(
    command="../../day_59/database-mcp-server/.venv/bin/python",
    args=[
        "../../day_59/database-mcp-server/server.py"
    ],
)


async def main():
    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()

            print("Connected to MCP server!")

            # 1. Discover available tools
            tools_result = await session.list_tools()

            print("\nAvailable tools:")
            for tool in tools_result.tools:
                print(f"- {tool.name}: {tool.description}")

            # 2. Call list_tables
            result = await session.call_tool("list_tables")

            print("\nDatabase tables:")
            for item in result.content:
                if item.type == "text":
                    print("-", item.text)

            # 3. Call query_database
            query_result = await session.call_tool(
                "query_database",
                arguments={
                    "sql": "SELECT * FROM products"
                },
            )

            print("\nProduct records:")

            # 4. Display the returned results
            for item in query_result.content:
                if item.type == "text":
                    try:
                        product = json.loads(item.text)
                        print(json.dumps(product, indent=2))
                    except json.JSONDecodeError:
                        print(item.text)

                    print("-" * 30)


if __name__ == "__main__":
    asyncio.run(main())