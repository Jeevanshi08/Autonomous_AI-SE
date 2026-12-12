
import sys
from contextlib import asynccontextmanager
from pathlib import Path
from typing import Any, AsyncIterator

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

PROJECT_ROOT = Path(__file__).resolve().parents[3]
SERVER_PATH = PROJECT_ROOT / "backend" / "app" / "tools" / "filesystem_server.py"


@asynccontextmanager
async def connect_filesystem_server() -> AsyncIterator[ClientSession]:
    """Connect to the project filesystem MCP server."""
    if not SERVER_PATH.is_file():
        raise FileNotFoundError(f"MCP server not found: {SERVER_PATH}")

    server_params = StdioServerParameters(
        command=sys.executable,
        args=["-u", str(SERVER_PATH)],
        cwd=str(PROJECT_ROOT),
        env=None,
    )

    async with stdio_client(server_params) as (read_stream, write_stream):
        async with ClientSession(read_stream, write_stream) as session:
            await session.initialize()
            yield session


async def discover_filesystem_tools() -> list[dict[str, Any]]:
    """Discover tools exposed by the filesystem MCP server."""
    async with connect_filesystem_server() as session:
        result = await session.list_tools()

        return [
            {
                "name": tool.name,
                "description": tool.description,
                "input_schema": tool.inputSchema,
            }
            for tool in result.tools
        ]


async def call_filesystem_tool(
    tool_name: str,
    arguments: dict[str, Any],
) -> str:
    """Invoke a discovered filesystem MCP tool."""
    allowed_tools = {"list_files", "read_file", "write_file"}

    if tool_name not in allowed_tools:
        raise ValueError(f"Unsupported filesystem tool: {tool_name}")

    async with connect_filesystem_server() as session:
        result = await session.call_tool(tool_name, arguments)

        if result.isError:
            raise RuntimeError(f"MCP tool failed: {tool_name}")

        return "\n".join(
            block.text
            for block in result.content
            if hasattr(block, "text")
        )
