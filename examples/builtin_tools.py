"""
Example: Using Built-in Tools

This example shows how to use the built-in tools provided by MCLite.
"""

from mclite import MCPServer
from mclite.tools.builtin import (
    add, subtract, multiply, divide,
    text_upper, text_lower, text_split,
    datetime_now, json_parse, json_stringify,
    get_all_builtin_tools
)

server = MCPServer(
    name="builtin-tools-server",
    version="1.0.0"
)

# Register all built-in tools
for tool in get_all_builtin_tools():
    server.register_tool(tool)

# Or register specific tools
# server.register_tool(add)
# server.register_tool(text_upper)
# server.register_tool(datetime_now)

if __name__ == "__main__":
    print(f"Server: {server.name}")
    print(f"Tools: {list(server.tools.keys())}")
    server.run()
