#!/usr/bin/env python3
"""
Simple MCP Server for SQLite Database Operations
This server provides tools to interact with SQLite databases through MCP.
"""

import asyncio
import json
import sqlite3
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional

# MCP imports
from mcp.server import Server
from mcp.server.models import InitializationOptions
from mcp.server.stdio import stdio_server
from mcp.types import (
    CallToolRequest,
    CallToolResult,
    ListToolsRequest,
    ListToolsResult,
    Tool,
    TextContent,
)

# Initialize the MCP server
server = Server("sqlite-mcp-server")

# Database path - will be set when server starts
DB_PATH: Optional[str] = None

def get_db_connection():
    """Get a connection to the SQLite database."""
    if not DB_PATH:
        raise ValueError("Database path not set")
    return sqlite3.connect(DB_PATH)

def execute_query(query: str, params: tuple = ()) -> List[Dict[str, Any]]:
    """Execute a SQL query and return results as a list of dictionaries."""
    conn = get_db_connection()
    conn.row_factory = sqlite3.Row  # Enable column access by name
    cursor = conn.cursor()
    
    try:
        cursor.execute(query, params)
        if query.strip().upper().startswith(('SELECT', 'PRAGMA')):
            rows = cursor.fetchall()
            return [dict(row) for row in rows]
        else:
            conn.commit()
            return [{"message": f"Query executed successfully. Rows affected: {cursor.rowcount}"}]
    except sqlite3.Error as e:
        return [{"error": f"SQLite error: {str(e)}"}]
    finally:
        conn.close()

@server.list_tools()
async def handle_list_tools() -> ListToolsResult:
    """List available tools for SQLite operations."""
    return ListToolsResult(
        tools=[
            Tool(
                name="execute_sql",
                description="Execute a SQL query on the database",
                inputSchema={
                    "type": "object",
                    "properties": {
                        "query": {
                            "type": "string",
                            "description": "The SQL query to execute"
                        },
                        "params": {
                            "type": "array",
                            "description": "Parameters for parameterized queries",
                            "items": {"type": "string"}
                        }
                    },
                    "required": ["query"]
                }
            ),
            Tool(
                name="get_schema",
                description="Get the database schema (table structure)",
                inputSchema={
                    "type": "object",
                    "properties": {}
                }
            ),
            Tool(
                name="list_tables",
                description="List all tables in the database",
                inputSchema={
                    "type": "object",
                    "properties": {}
                }
            ),
            Tool(
                name="get_table_info",
                description="Get detailed information about a specific table",
                inputSchema={
                    "type": "object",
                    "properties": {
                        "table_name": {
                            "type": "string",
                            "description": "Name of the table to get info for"
                        }
                    },
                    "required": ["table_name"]
                }
            )
        ]
    )

@server.call_tool()
async def handle_call_tool(name: str, arguments: Dict[str, Any]) -> CallToolResult:
    """Handle tool calls for SQLite operations."""
    
    if name == "execute_sql":
        query = arguments.get("query", "")
        params = tuple(arguments.get("params", []))
        
        if not query.strip():
            return CallToolResult(
                content=[TextContent(type="text", text="Error: Query cannot be empty")]
            )
        
        results = execute_query(query, params)
        result_text = json.dumps(results, indent=2)
        
        return CallToolResult(
            content=[TextContent(type="text", text=result_text)]
        )
    
    elif name == "get_schema":
        schema_query = "SELECT sql FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'"
        results = execute_query(schema_query)
        schema_text = json.dumps(results, indent=2)
        
        return CallToolResult(
            content=[TextContent(type="text", text=schema_text)]
        )
    
    elif name == "list_tables":
        tables_query = "SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'"
        results = execute_query(tables_query)
        tables_text = json.dumps(results, indent=2)
        
        return CallToolResult(
            content=[TextContent(type="text", text=tables_text)]
        )
    
    elif name == "get_table_info":
        table_name = arguments.get("table_name", "")
        if not table_name:
            return CallToolResult(
                content=[TextContent(type="text", text="Error: Table name is required")]
            )
        
        # Get table schema
        schema_query = f"SELECT sql FROM sqlite_master WHERE type='table' AND name='{table_name}'"
        schema_results = execute_query(schema_query)
        
        # Get table info (columns)
        info_query = f"PRAGMA table_info({table_name})"
        info_results = execute_query(info_query)
        
        result = {
            "schema": schema_results,
            "columns": info_results
        }
        
        return CallToolResult(
            content=[TextContent(type="text", text=json.dumps(result, indent=2))]
        )
    
    else:
        return CallToolResult(
            content=[TextContent(type="text", text=f"Unknown tool: {name}")]
        )

async def main():
    """Main function to run the MCP server."""
    global DB_PATH
    
    # Set the database path
    DB_PATH = "employees.db"
    
    # Check if database exists
    if not Path(DB_PATH).exists():
        print(f"Error: Database file '{DB_PATH}' not found", file=sys.stderr)
        sys.exit(1)
    
    # Run the server
    async with stdio_server() as (read_stream, write_stream):
        await server.run(
            read_stream,
            write_stream,
            InitializationOptions(
                server_name="sqlite-mcp-server",
                server_version="1.0.0",
                capabilities=server.get_capabilities(
                    notification_options=None,
                    experimental_capabilities=None,
                ),
            ),
        )

if __name__ == "__main__":
    asyncio.run(main())
