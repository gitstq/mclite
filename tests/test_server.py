"""Tests for MCPServer module."""

import pytest
from mclite.core.server import MCPServer
from mclite.core.tool import tool
from mclite.core.resource import resource
from mclite.core.prompt import prompt


class TestMCPServer:
    """Tests for MCPServer class."""
    
    def test_server_creation(self):
        """Test creating an MCPServer instance."""
        server = MCPServer("test-server", "1.0.0")
        
        assert server.name == "test-server"
        assert server.version == "1.0.0"
        assert server.tools == {}
        assert server.resources == {}
        assert server.prompts == {}
    
    def test_register_tool(self):
        """Test registering a tool."""
        server = MCPServer("test")
        
        @tool
        def sample_tool(x: int) -> int:
            """Sample tool."""
            return x
        
        server.register_tool(sample_tool)
        
        assert "sample_tool" in server.tools
        assert server.tools["sample_tool"] == sample_tool
    
    def test_tool_decorator(self):
        """Test server.tool decorator."""
        server = MCPServer("test")
        
        @server.tool
        def decorated_tool(x: int) -> int:
            """Decorated tool."""
            return x
        
        assert "decorated_tool" in server.tools
    
    def test_register_resource(self):
        """Test registering a resource."""
        server = MCPServer("test")
        
        @resource(uri="test://data")
        def test_data() -> str:
            """Test data."""
            return "data"
        
        server.register_resource(test_data)
        
        assert "test://data" in server.resources
    
    def test_resource_decorator(self):
        """Test server.resource decorator."""
        server = MCPServer("test")
        
        @server.resource(uri="config://settings")
        def settings() -> str:
            """Settings."""
            return "{}"
        
        assert "config://settings" in server.resources
    
    def test_register_prompt(self):
        """Test registering a prompt."""
        server = MCPServer("test")
        
        @prompt
        def test_prompt(topic: str) -> str:
            """Test prompt."""
            return f"Write about {topic}"
        
        server.register_prompt(test_prompt)
        
        assert "test_prompt" in server.prompts
    
    def test_prompt_decorator(self):
        """Test server.prompt decorator."""
        server = MCPServer("test")
        
        @server.prompt
        def another_prompt(text: str) -> str:
            """Another prompt."""
            return f"Summarize: {text}"
        
        assert "another_prompt" in server.prompts
    
    def test_server_with_description(self):
        """Test server with description."""
        server = MCPServer(
            name="test",
            version="1.0.0",
            description="Test server description"
        )
        
        assert server.description == "Test server description"
