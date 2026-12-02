
# AI-Powered Database Assistant using MCP

An AI-powered database assistant that connects a local LLM (Qwen 2.5 3B) to a SQLite database through the Model Context Protocol (MCP).

Users can ask questions in natural language. The AI decides which database tool to call, the MCP client communicates with the MCP server, and the server retrieves the requested data.

## Architecture

```text
          User
           |
           | Natural language question
           v
     Ollama (Qwen 2.5 3B)
           |
           | Tool call decision
           v
       MCP Client
           |
           | MCP over stdio
           v
       MCP Server
           |
           | Database functions
           v
      SQLite Database
           |
           | Query results
           v
       MCP Client
           |
           | Results sent to AI
           v
     Ollama (Qwen 2.5 3B)
           |
           v
      Natural language answer
```

## Features

- Local AI inference using Ollama and Qwen 2.5 3B.
- MCP server built with Python FastMCP.
- MCP client using the official Python MCP SDK.
- Automatic tool discovery using MCP.
- Natural-language database questions.
- SQLite database integration.
- Read-only SQL query execution.
- Automated tests using pytest.

## MCP Tools

| Tool | Description |
|---|---|
| `get_tables` | Lists available database tables |
| `read_query` | Executes read-only SQL SELECT queries |

## Tech Stack

- Python 3.12
- Model Context Protocol (MCP)
- FastMCP
- SQLite
- Ollama
- Qwen 2.5 3B
- Pytest

## Project Structure

```text
database-mcp-project/
├── server/
│   ├── __init__.py
│   ├── database.py
│   └── mcp_server.py
├── client/
│   └── mcp_client.py
├── data/
│   └── sample.db
├── tests/
│   └── test_tools.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Setup

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd database-mcp-project
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Install Ollama and download the model

Install Ollama, then run:

```bash
ollama pull qwen2.5:3b
```

Make sure the Ollama service is running.

### 5. Run the AI database assistant

From the project root:

```bash
python client/mcp_client.py
```

The client starts the MCP server automatically through stdio.

## Example Questions

- Which product is the most expensive?
- What is the average price of all products?

Example response:

```text
The most expensive product is a Laptop
priced at 75000.0.
```

## Run Tests

```bash
python -m pytest -v
```

Current test result: **3 passed**.

## Security

- SQLite database is opened in read-only mode.
- The database query function permits queries beginning with SELECT or WITH.
- SQLite read-only mode provides an additional protection against database modifications.

This is a learning project, not a production-grade SQL security sandbox. Model-generated queries should be validated and access should be restricted further before production use.

## What I Learned

- MCP client-server architecture.
- MCP tool discovery and execution.
- Connecting local LLMs with external tools.
- Tool calling using Ollama.
- SQLite integration with MCP.
- Building an AI workflow using Python.
