"""
MCP Server implementation for MCLite framework.

This module provides the MCPServer class which is the main entry point for creating
MCP servers with tools, resources, and prompts.
"""

from __future__ import annotations

import asyncio
import json
import logging
import os
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional, Union

from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.types import (
    GetPromptResult,
    Prompt as MCPPrompt,
    PromptArgument,
    ReadResourceResult,
    Resource as MCPResource,
    TextContent,
    Tool as MCPTool,
)

from mclite.core.prompt import Prompt
from mclite.core.resource import Resource
from mclite.core.tool import Tool

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    stream=sys.stderr,
)
logger = logging.getLogger("mclite")


@dataclass
class MCPServer:
    """
    A lightweight MCP server for building AI tool servers.
    
    MCPServer provides a simple, decorator-based API for creating MCP servers.
    Simply create a server instance, register tools using the @tool decorator,
    and call run() to start the server.
    
    Example:
        from mclite import MCPServer, tool
        
        server = MCPServer("my-server", "1.0.0")
        
        @tool
        def hello(name: str) -> str:
            '''Say hello to someone.'''
            return f"Hello, {name}!"
        
        if __name__ == "__main__":
            server.run()
    
    Attributes:
        name: The name of the MCP server
        version: The version of the server (default: "1.0.0")
        description: A description of what the server does
        tools: Dictionary of registered tools
        resources: Dictionary of registered resources
        prompts: Dictionary of registered prompts
    """
    name: str
    version: str = "1.0.0"
    description: str = ""
    tools: Dict[str, Tool] = field(default_factory=dict)
    resources: Dict[str, Resource] = field(default_factory=dict)
    prompts: Dict[str, Prompt] = field(default_factory=dict)
    
    _server: Optional[Server] = field(default=None, repr=False)
    _initialized: bool = field(default=False, repr=False)
    
    def __post_init__(self):
        """Initialize the MCP server instance."""
        self._server = Server(
            name=self.name,
            version=self.version,
        )
        self._setup_handlers()
    
    def _setup_handlers(self):
        """Set up MCP protocol handlers."""
        @self._server.list_tools()
        async def list_tools() -> List[MCPTool]:
            """Return list of available tools."""
            return [
                MCPTool(
                    name=tool.name,
                    description=tool.description,
                    inputSchema=tool.get_input_schema(),
                )
                for tool in self.tools.values()
            ]
        
        @self._server.call_tool()
        async def call_tool(name: str, arguments: Dict[str, Any]) -> List[TextContent]:
            """Execute a tool and return the result."""
            if name not in self.tools:
                raise ValueError(f"Unknown tool: {name}")
            
            tool = self.tools[name]
            
            try:
                result = await tool.execute(**arguments)
                
                # Convert result to string
                if isinstance(result, str):
                    text = result
                elif isinstance(result, dict) or isinstance(result, list):
                    text = json.dumps(result, indent=2, ensure_ascii=False)
                else:
                    text = str(result)
                
                return [TextContent(type="text", text=text)]
            
            except Exception as e:
                logger.error(f"Error executing tool {name}: {e}")
                return [TextContent(type="text", text=f"Error: {str(e)}")]
        
        @self._server.list_resources()
        async def list_resources() -> List[MCPResource]:
            """Return list of available resources."""
            return [
                MCPResource(
                    uri=resource.uri,
                    name=resource.name,
                    description=resource.description,
                    mimeType=resource.mime_type,
                )
                for resource in self.resources.values()
            ]
        
        @self._server.read_resource()
        async def read_resource(uri: str) -> ReadResourceResult:
            """Read a resource by URI."""
            # Find resource by URI
            resource = None
            for r in self.resources.values():
                if r.uri == uri:
                    resource = r
                    break
            
            if resource is None:
                raise ValueError(f"Unknown resource: {uri}")
            
            content = await resource.read()
            
            return ReadResourceResult(
                contents=[{
                    "uri": uri,
                    "mimeType": resource.mime_type,
                    "text": content,
                }]
            )
        
        @self._server.list_prompts()
        async def list_prompts() -> List[MCPPrompt]:
            """Return list of available prompts."""
            return [
                MCPPrompt(
                    name=prompt.name,
                    description=prompt.description,
                    arguments=[
                        PromptArgument(
                            name=arg.name,
                            description=arg.description,
                            required=arg.required,
                        )
                        for arg in prompt.arguments
                    ],
                )
                for prompt in self.prompts.values()
            ]
        
        @self._server.get_prompt()
        async def get_prompt(name: str, arguments: Dict[str, str]) -> GetPromptResult:
            """Get a prompt by name with arguments."""
            if name not in self.prompts:
                raise ValueError(f"Unknown prompt: {name}")
            
            prompt = self.prompts[name]
            messages = await prompt.render(**arguments)
            
            return GetPromptResult(
                description=prompt.description,
                messages=messages,
            )
    
    def register_tool(self, tool: Tool) -> None:
        """
        Register a tool with the server.
        
        Args:
            tool: The Tool instance to register
        """
        self.tools[tool.name] = tool
        logger.info(f"Registered tool: {tool.name}")
    
    def register_resource(self, resource: Resource) -> None:
        """
        Register a resource with the server.
        
        Args:
            resource: The Resource instance to register
        """
        self.resources[resource.uri] = resource
        logger.info(f"Registered resource: {resource.uri}")
    
    def register_prompt(self, prompt: Prompt) -> None:
        """
        Register a prompt with the server.
        
        Args:
            prompt: The Prompt instance to register
        """
        self.prompts[prompt.name] = prompt
        logger.info(f"Registered prompt: {prompt.name}")
    
    def tool(
        self,
        func: Optional[Callable] = None,
        *,
        name: Optional[str] = None,
        description: Optional[str] = None
    ) -> Callable:
        """
        Decorator to register a function as a tool.
        
        Example:
            @server.tool
            def my_tool(x: int) -> str:
                '''Convert integer to string.'''
                return str(x)
        
        Args:
            func: The function to register
            name: Optional custom name for the tool
            description: Optional custom description
            
        Returns:
            The decorated function
        """
        from mclite.core.tool import tool as tool_decorator
        
        def decorator(f: Callable) -> Callable:
            t = tool_decorator(name=name, description=description)(f)
            self.register_tool(t)
            return f
        
        if func is not None:
            return decorator(func)
        return decorator
    
    def resource(
        self,
        func: Optional[Callable] = None,
        *,
        uri: Optional[str] = None,
        name: Optional[str] = None,
        description: Optional[str] = None,
        mime_type: str = "text/plain"
    ) -> Callable:
        """
        Decorator to register a function as a resource.
        
        Example:
            @server.resource(uri="config://settings")
            def get_settings() -> str:
                '''Get application settings.'''
                return json.dumps({"debug": True})
        
        Args:
            func: The function to register
            uri: The URI of the resource
            name: A human-readable name
            description: A description
            mime_type: The MIME type
            
        Returns:
            The decorated function
        """
        from mclite.core.resource import resource as resource_decorator
        
        def decorator(f: Callable) -> Callable:
            r = resource_decorator(
                uri=uri,
                name=name,
                description=description,
                mime_type=mime_type
            )(f)
            self.register_resource(r)
            return f
        
        if func is not None:
            return decorator(func)
        return decorator
    
    def prompt(
        self,
        func: Optional[Callable] = None,
        *,
        name: Optional[str] = None,
        description: Optional[str] = None
    ) -> Callable:
        """
        Decorator to register a function as a prompt.
        
        Example:
            @server.prompt
            def code_review(code: str) -> str:
                '''Generate a code review prompt.'''
                return f"Please review this code:\\n{code}"
        
        Args:
            func: The function to register
            name: Optional custom name
            description: Optional custom description
            
        Returns:
            The decorated function
        """
        from mclite.core.prompt import prompt as prompt_decorator
        
        def decorator(f: Callable) -> Callable:
            p = prompt_decorator(name=name, description=description)(f)
            self.register_prompt(p)
            return f
        
        if func is not None:
            return decorator(func)
        return decorator
    
    def load_tools_from_module(self, module: Any) -> None:
        """
        Load all tools from a module.
        
        Args:
            module: The module to load tools from
        """
        for name in dir(module):
            obj = getattr(module, name)
            if isinstance(obj, Tool):
                self.register_tool(obj)
    
    def run(self, transport: str = "stdio") -> None:
        """
        Run the MCP server.
        
        Args:
            transport: The transport protocol to use (default: "stdio")
        """
        logger.info(f"Starting MCP server: {self.name} v{self.version}")
        logger.info(f"Tools: {list(self.tools.keys())}")
        logger.info(f"Resources: {list(self.resources.keys())}")
        logger.info(f"Prompts: {list(self.prompts.keys())}")
        
        if transport == "stdio":
            asyncio.run(self._run_stdio())
        else:
            raise ValueError(f"Unsupported transport: {transport}")
    
    async def _run_stdio(self) -> None:
        """Run the server using stdio transport."""
        async with stdio_server() as (read_stream, write_stream):
            await self._server.run(
                read_stream,
                write_stream,
                self._server.create_initialization_options(),
            )
