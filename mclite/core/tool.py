"""
Tool module for MCLite framework.

This module provides the Tool class and @tool decorator for defining MCP tools.
"""

from __future__ import annotations

import inspect
from dataclasses import dataclass, field
from typing import Any, Callable, Dict, List, Optional, Type, get_type_hints

from pydantic import BaseModel, create_model


@dataclass
class ToolParameter:
    """Represents a parameter for a tool."""
    name: str
    type_hint: Type
    description: str = ""
    default: Any = inspect.Parameter.empty
    required: bool = True


@dataclass
class Tool:
    """
    Represents an MCP tool that can be called by an LLM.
    
    Attributes:
        name: The name of the tool
        description: A description of what the tool does
        func: The Python function that implements the tool
        parameters: List of tool parameters
    """
    name: str
    description: str
    func: Callable
    parameters: List[ToolParameter] = field(default_factory=list)
    
    def __post_init__(self):
        """Extract parameters from the function signature if not provided."""
        if not self.parameters:
            self.parameters = self._extract_parameters()
    
    def _extract_parameters(self) -> List[ToolParameter]:
        """Extract parameters from the function signature."""
        params = []
        sig = inspect.signature(self.func)
        type_hints = get_type_hints(self.func)
        
        for param_name, param in sig.parameters.items():
            if param_name in ('self', 'cls'):
                continue
                
            type_hint = type_hints.get(param_name, Any)
            description = ""
            
            # Try to extract description from docstring
            doc = inspect.getdoc(self.func)
            if doc:
                # Simple parsing for parameter descriptions
                lines = doc.split('\n')
                for i, line in enumerate(lines):
                    if f':param {param_name}:' in line or f':{param_name}:' in line:
                        description = line.split(':', 1)[-1].strip()
                        break
                    if f'Args:' in line or f'Arguments:' in line:
                        # Look for parameter in the Args section
                        for j in range(i + 1, len(lines)):
                            if lines[j].strip().startswith(f'{param_name}:'):
                                description = lines[j].split(':', 1)[-1].strip()
                                break
                            if lines[j].strip() and not lines[j].startswith(' '):
                                break
            
            params.append(ToolParameter(
                name=param_name,
                type_hint=type_hint,
                description=description,
                default=param.default,
                required=param.default is inspect.Parameter.empty
            ))
        
        return params
    
    def get_input_schema(self) -> Dict[str, Any]:
        """
        Generate JSON Schema for the tool input.
        
        Returns:
            A dictionary containing the JSON Schema for the tool parameters.
        """
        properties = {}
        required = []
        
        for param in self.parameters:
            prop = self._type_to_json_schema(param.type_hint)
            if param.description:
                prop["description"] = param.description
            properties[param.name] = prop
            
            if param.required:
                required.append(param.name)
        
        return {
            "type": "object",
            "properties": properties,
            "required": required if required else None,
        }
    
    def _type_to_json_schema(self, type_hint: Type) -> Dict[str, Any]:
        """Convert a Python type hint to JSON Schema."""
        origin = getattr(type_hint, "__origin__", None)
        
        if type_hint is str:
            return {"type": "string"}
        elif type_hint is int:
            return {"type": "integer"}
        elif type_hint is float:
            return {"type": "number"}
        elif type_hint is bool:
            return {"type": "boolean"}
        elif type_hint is list or origin is list:
            if origin is list and hasattr(type_hint, "__args__"):
                item_type = type_hint.__args__[0]
                return {
                    "type": "array",
                    "items": self._type_to_json_schema(item_type)
                }
            return {"type": "array"}
        elif type_hint is dict or origin is dict:
            return {"type": "object"}
        elif hasattr(type_hint, "__pydantic_core_schema__"):
            # Pydantic model
            return type_hint.model_json_schema()
        else:
            return {"type": "string"}
    
    async def execute(self, **kwargs) -> Any:
        """
        Execute the tool with the given arguments.
        
        Args:
            **kwargs: Keyword arguments to pass to the tool function
            
        Returns:
            The result of the tool function
        """
        result = self.func(**kwargs)
        
        # Handle async functions
        if inspect.iscoroutine(result):
            result = await result
        
        return result


def tool(
    func: Optional[Callable] = None,
    *,
    name: Optional[str] = None,
    description: Optional[str] = None
) -> Callable:
    """
    Decorator to mark a function as an MCP tool.
    
    Can be used with or without arguments:
    
        @tool
        def my_tool(x: int) -> str:
            return str(x)
            
        @tool(name="custom_name", description="Custom description")
        def another_tool(x: int) -> str:
            return str(x)
    
    Args:
        func: The function to decorate (when used without parentheses)
        name: Optional custom name for the tool
        description: Optional custom description for the tool
        
    Returns:
        A Tool instance or a decorator function
    """
    def decorator(f: Callable) -> Tool:
        tool_name = name or f.__name__
        tool_description = description or inspect.getdoc(f) or f"No description for {tool_name}"
        
        return Tool(
            name=tool_name,
            description=tool_description,
            func=f
        )
    
    if func is not None:
        # Called as @tool without parentheses
        return decorator(func)
    
    # Called as @tool() or @tool(name=..., description=...)
    return decorator
