"""
Helper utilities for MCLite framework.
"""

import json
import re
from typing import Any, Dict


def to_snake_case(name: str) -> str:
    """Convert a string to snake_case."""
    s1 = re.sub('(.)([A-Z][a-z]+)', r'\1_\2', name)
    return re.sub('([a-z0-9])([A-Z])', r'\1_\2', s1).lower()


def to_camel_case(name: str) -> str:
    """Convert a string to camelCase."""
    components = name.split('_')
    return components[0] + ''.join(x.title() for x in components[1:])


def generate_docs(tool_name: str, description: str, parameters: Dict[str, Any]) -> str:
    """
    Generate documentation for a tool.
    
    Args:
        tool_name: Name of the tool
        description: Description of the tool
        parameters: JSON Schema of the tool parameters
        
    Returns:
        Markdown documentation string
    """
    doc = f"## {tool_name}\n\n"
    doc += f"{description}\n\n"
    
    if parameters.get("properties"):
        doc += "### Parameters\n\n"
        for param_name, param_info in parameters["properties"].items():
            param_type = param_info.get("type", "any")
            param_desc = param_info.get("description", "")
            doc += f"- `{param_name}` ({param_type}): {param_desc}\n"
    
    return doc


def validate_json_schema(schema: Dict[str, Any]) -> bool:
    """
    Validate a JSON Schema structure.
    
    Args:
        schema: The JSON Schema to validate
        
    Returns:
        True if valid, False otherwise
    """
    try:
        # Basic validation
        if not isinstance(schema, dict):
            return False
        
        if "type" not in schema:
            return False
        
        valid_types = {"object", "array", "string", "number", "integer", "boolean", "null"}
        if schema["type"] not in valid_types:
            return False
        
        # Validate properties if object type
        if schema["type"] == "object":
            if "properties" in schema:
                if not isinstance(schema["properties"], dict):
                    return False
        
        return True
    
    except Exception:
        return False


def format_error(error: Exception) -> str:
    """Format an exception as a user-friendly error message."""
    return f"Error: {type(error).__name__}: {str(error)}"
