"""Tests for Tool module."""

import pytest
from mclite.core.tool import Tool, tool


class TestTool:
    """Tests for Tool class."""
    
    def test_tool_creation(self):
        """Test creating a Tool instance."""
        def sample_func(x: int) -> str:
            return str(x)
        
        t = Tool(
            name="sample",
            description="Sample tool",
            func=sample_func
        )
        
        assert t.name == "sample"
        assert t.description == "Sample tool"
        assert t.func == sample_func
    
    def test_tool_parameter_extraction(self):
        """Test automatic parameter extraction."""
        def func_with_params(a: int, b: str, c: float = 1.0) -> str:
            return f"{a}, {b}, {c}"
        
        t = Tool(
            name="test",
            description="Test",
            func=func_with_params
        )
        
        assert len(t.parameters) == 3
        assert t.parameters[0].name == "a"
        assert t.parameters[0].required is True
        assert t.parameters[2].name == "c"
        assert t.parameters[2].required is False
    
    def test_tool_input_schema(self):
        """Test JSON schema generation."""
        def typed_func(name: str, count: int, active: bool = True) -> str:
            return f"{name}: {count} ({active})"
        
        t = Tool(name="typed", description="Typed func", func=typed_func)
        schema = t.get_input_schema()
        
        assert schema["type"] == "object"
        assert schema["properties"]["name"]["type"] == "string"
        assert schema["properties"]["count"]["type"] == "integer"
        assert schema["properties"]["active"]["type"] == "boolean"
    
    @pytest.mark.asyncio
    async def test_tool_execution(self):
        """Test async tool execution."""
        def add(a: int, b: int) -> int:
            return a + b
        
        t = Tool(name="add", description="Add numbers", func=add)
        result = await t.execute(a=1, b=2)
        
        assert result == 3


class TestToolDecorator:
    """Tests for @tool decorator."""
    
    def test_decorator_without_args(self):
        """Test @tool without arguments."""
        @tool
        def simple_tool(x: int) -> int:
            """Simple tool."""
            return x * 2
        
        assert isinstance(simple_tool, Tool)
        assert simple_tool.name == "simple_tool"
    
    def test_decorator_with_name(self):
        """Test @tool with custom name."""
        @tool(name="custom_name")
        def my_tool(x: int) -> int:
            """My tool."""
            return x
        
        assert my_tool.name == "custom_name"
    
    def test_decorator_with_description(self):
        """Test @tool with custom description."""
        @tool(description="Custom description here")
        def another_tool(x: int) -> int:
            """Original docstring."""
            return x
        
        assert another_tool.description == "Custom description here"
