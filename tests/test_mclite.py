"""Tests for MCLite framework."""

import pytest


def test_import():
    """Test that mclite can be imported."""
    import mclite
    assert mclite.__version__ == "1.0.0"


def test_tool_decorator():
    """Test the @tool decorator."""
    from mclite import tool
    
    @tool
    def sample_tool(x: int) -> str:
        """Sample tool for testing."""
        return str(x)
    
    assert sample_tool.name == "sample_tool"
    assert sample_tool.description == "Sample tool for testing."
    assert len(sample_tool.parameters) == 1
    assert sample_tool.parameters[0].name == "x"


def test_tool_execution():
    """Test tool execution."""
    from mclite import tool
    import asyncio
    
    @tool
    def add(a: int, b: int) -> int:
        """Add two numbers."""
        return a + b
    
    result = asyncio.run(add.execute(a=1, b=2))
    assert result == 3


def test_tool_schema():
    """Test tool JSON schema generation."""
    from mclite import tool
    
    @tool
    def test_tool(name: str, count: int = 5) -> str:
        """Test tool with parameters."""
        return f"{name}: {count}"
    
    schema = test_tool.get_input_schema()
    assert schema["type"] == "object"
    assert "name" in schema["properties"]
    assert "count" in schema["properties"]
    assert "name" in schema["required"]
    assert "count" not in schema["required"]


def test_mcp_server_creation():
    """Test MCPServer creation."""
    from mclite import MCPServer
    
    server = MCPServer("test-server", "1.0.0")
    assert server.name == "test-server"
    assert server.version == "1.0.0"
    assert len(server.tools) == 0


def test_mcp_server_tool_registration():
    """Test tool registration on MCPServer."""
    from mclite import MCPServer, tool
    
    server = MCPServer("test-server")
    
    @tool
    def hello(name: str) -> str:
        """Say hello."""
        return f"Hello, {name}!"
    
    server.register_tool(hello)
    
    assert "hello" in server.tools
    assert len(server.tools) == 1


def test_mcp_server_decorator():
    """Test MCPServer.tool decorator."""
    from mclite import MCPServer
    
    server = MCPServer("test-server")
    
    @server.tool
    def greet(name: str) -> str:
        """Greet someone."""
        return f"Hi, {name}!"
    
    assert "greet" in server.tools


def test_resource_decorator():
    """Test the @resource decorator."""
    from mclite import resource
    
    @resource(uri="test://data")
    def test_resource() -> str:
        """Test resource."""
        return "test data"
    
    assert test_resource.uri == "test://data"
    assert test_resource.name == "test_resource"


def test_prompt_decorator():
    """Test the @prompt decorator."""
    from mclite import prompt
    
    @prompt
    def test_prompt(topic: str) -> str:
        """Test prompt."""
        return f"Write about {topic}"
    
    assert test_prompt.name == "test_prompt"
    assert len(test_prompt.arguments) == 1
    assert test_prompt.arguments[0].name == "topic"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
