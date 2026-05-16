"""
MCLite - A lightweight MCP server framework for building AI tool servers in minutes.

MCLite provides a simple, decorator-based API for creating MCP (Model Context Protocol) servers.
With MCLite, you can build AI tool servers that integrate with Claude, ChatGPT, and other LLMs
in just a few lines of code.

Example:
    from mclite import MCPServer, tool

    server = MCPServer("my-server")

    @tool
    def hello(name: str) -> str:
        '''Say hello to someone.'''
        return f"Hello, {name}!"

    server.run()
"""

__version__ = "1.0.0"
__author__ = "SOLO Agent"
__license__ = "MIT"

from mclite.core.server import MCPServer
from mclite.core.tool import Tool, tool
from mclite.core.resource import Resource, resource
from mclite.core.prompt import Prompt, prompt

__all__ = [
    "MCPServer",
    "Tool",
    "tool",
    "Resource", 
    "resource",
    "Prompt",
    "prompt",
    "__version__",
]
