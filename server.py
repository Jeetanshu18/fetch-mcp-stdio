#!/usr/bin/env python3
"""
Simple MCP stdio server that provides basic text manipulation tools.
"""

import asyncio
from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.types import Tool, TextContent

# Create server instance
server = Server("simple-text-server")


@server.list_tools()
async def list_tools() -> list[Tool]:
    """List available tools."""
    return [
        Tool(
            name="reverse_text",
            description="Reverses the input text",
            inputSchema={
                "type": "object",
                "properties": {
                    "text": {
                        "type": "string",
                        "description": "Text to reverse"
                    }
                },
                "required": ["text"]
            }
        ),
        Tool(
            name="count_words",
            description="Counts the number of words in the input text",
            inputSchema={
                "type": "object",
                "properties": {
                    "text": {
                        "type": "string",
                        "description": "Text to count words in"
                    }
                },
                "required": ["text"]
            }
        ),
        Tool(
            name="uppercase_text",
            description="Converts text to uppercase",
            inputSchema={
                "type": "object",
                "properties": {
                    "text": {
                        "type": "string",
                        "description": "Text to convert to uppercase"
                    }
                },
                "required": ["text"]
            }
        )
    ]


@server.call_tool()
async def call_tool(name: str, arguments: dict) -> list[TextContent]:
    """Handle tool calls."""
    if name == "reverse_text":
        text = arguments.get("text", "")
        reversed_text = text[::-1]
        return [TextContent(type="text", text=f"Reversed: {reversed_text}")]

    elif name == "count_words":
        text = arguments.get("text", "")
        word_count = len(text.split())
        return [TextContent(type="text", text=f"Word count: {word_count}")]

    elif name == "uppercase_text":
        text = arguments.get("text", "")
        upper_text = text.upper()
        return [TextContent(type="text", text=f"Uppercase: {upper_text}")]

    else:
        raise ValueError(f"Unknown tool: {name}")


async def main():
    """Run the server."""
    async with stdio_server() as (read_stream, write_stream):
        await server.run(
            read_stream,
            write_stream,
            server.create_initialization_options()
        )


if __name__ == "__main__":
    asyncio.run(main())
