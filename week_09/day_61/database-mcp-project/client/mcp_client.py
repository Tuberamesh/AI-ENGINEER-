
import asyncio
import json
import sys
import urllib.request

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL = "qwen2.5:3b"

server_params = StdioServerParameters(
    command=sys.executable,
    args=["-m", "server.mcp_server"],
)


def ask_ollama(messages, tools):
    payload = {
        "model": MODEL,
        "messages": messages,
        "tools": tools,
        "stream": False,
    }

    request = urllib.request.Request(
        OLLAMA_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )

    with urllib.request.urlopen(request) as response:
        return json.loads(response.read().decode("utf-8"))


async def main():
    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:

            await session.initialize()
            print("Connected to MCP server!")

            # Discover tools from MCP server
            tools_result = await session.list_tools()

            ollama_tools = [
                {
                    "type": "function",
                    "function": {
                        "name": tool.name,
                        "description": tool.description or "",
                        "parameters": tool.inputSchema,
                    },
                }
                for tool in tools_result.tools
            ]

            messages = [
                {
                    "role": "system",
                    "content": (
                        "You are a database assistant. "
                        "Use MCP tools to answer database questions. "
                        "The products table has columns: "
                        "id, name, category, price. "
                        "Use only read-only SELECT SQL queries."
                    ),
                },
                {
                    "role": "user",
                    "content": "What is the average price of all products?"
                },
            ]

            # Ask the AI and execute any requested MCP tools
            while True:
                response = ask_ollama(messages, ollama_tools)
                assistant_message = response["message"]
                messages.append(assistant_message)

                tool_calls = assistant_message.get("tool_calls", [])

                if not tool_calls:
                    print("\nAI Answer:")
                    print(assistant_message["content"])
                    break

                for tool_call in tool_calls:
                    name = tool_call["function"]["name"]
                    arguments = tool_call["function"]["arguments"]

                    print(f"\nAI is calling MCP tool: {name}")

                    result = await session.call_tool(
                        name,
                        arguments=arguments,
                    )

                    tool_output = "\n".join(
                        item.text
                        for item in result.content
                        if item.type == "text"
                    )

                    messages.append({
                        "role": "tool",
                        "tool_name": name,
                        "content": tool_output,
                    })


if __name__ == "__main__":
    asyncio.run(main())
