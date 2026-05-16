"""
Built-in tools for MCLite framework.

These are ready-to-use tools that can be imported and registered with your MCP server.
"""

import json
from datetime import datetime
from typing import Any, Dict, List, Optional

from mclite.core.tool import Tool, tool


# ============ Echo Tool ============

@tool
def echo(message: str) -> str:
    """Echo back the input message.
    
    Useful for testing MCP connections.
    
    Args:
        message: The message to echo back
        
    Returns:
        The same message
    """
    return message


echo_tool = echo


# ============ JSON Tools ============

@tool
def json_parse(json_string: str) -> Dict[str, Any]:
    """Parse a JSON string into a Python object.
    
    Args:
        json_string: A valid JSON string
        
    Returns:
        The parsed JSON object
    """
    return json.loads(json_string)


@tool
def json_stringify(obj: Dict[str, Any], indent: int = 2) -> str:
    """Convert a Python object to a JSON string.
    
    Args:
        obj: The object to convert
        indent: Number of spaces for indentation (default: 2)
        
    Returns:
        A JSON string representation
    """
    return json.dumps(obj, indent=indent, ensure_ascii=False)


@tool
def json_validate(json_string: str) -> Dict[str, Any]:
    """Validate a JSON string and return parsed result.
    
    Args:
        json_string: The JSON string to validate
        
    Returns:
        A dict with 'valid' boolean and 'data' or 'error'
    """
    try:
        data = json.loads(json_string)
        return {"valid": True, "data": data}
    except json.JSONDecodeError as e:
        return {"valid": False, "error": str(e)}


json_tool = Tool(
    name="json",
    description="JSON manipulation tools",
    func=json_parse,
)


# ============ Math Tools ============

@tool
def add(a: float, b: float) -> float:
    """Add two numbers.
    
    Args:
        a: First number
        b: Second number
        
    Returns:
        Sum of a and b
    """
    return a + b


@tool
def subtract(a: float, b: float) -> float:
    """Subtract b from a.
    
    Args:
        a: First number
        b: Second number
        
    Returns:
        a minus b
    """
    return a - b


@tool
def multiply(a: float, b: float) -> float:
    """Multiply two numbers.
    
    Args:
        a: First number
        b: Second number
        
    Returns:
        Product of a and b
    """
    return a * b


@tool
def divide(a: float, b: float) -> float:
    """Divide a by b.
    
    Args:
        a: Numerator
        b: Denominator
        
    Returns:
        a divided by b
        
    Raises:
        ValueError: If b is zero
    """
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


@tool
def power(base: float, exponent: float) -> float:
    """Raise base to the power of exponent.
    
    Args:
        base: The base number
        exponent: The exponent
        
    Returns:
        base raised to the power of exponent
    """
    return base ** exponent


@tool
def sqrt(number: float) -> float:
    """Calculate the square root of a number.
    
    Args:
        number: The number to calculate square root for
        
    Returns:
        The square root
    """
    import math
    return math.sqrt(number)


math_tool = Tool(
    name="math",
    description="Mathematical operations",
    func=add,
)


# ============ Text Tools ============

@tool
def text_length(text: str) -> int:
    """Get the length of a text string.
    
    Args:
        text: The text to measure
        
    Returns:
        Number of characters
    """
    return len(text)


@tool
def text_upper(text: str) -> str:
    """Convert text to uppercase.
    
    Args:
        text: The text to convert
        
    Returns:
        Uppercase text
    """
    return text.upper()


@tool
def text_lower(text: str) -> str:
    """Convert text to lowercase.
    
    Args:
        text: The text to convert
        
    Returns:
        Lowercase text
    """
    return text.lower()


@tool
def text_split(text: str, delimiter: str = " ") -> List[str]:
    """Split text by delimiter.
    
    Args:
        text: The text to split
        delimiter: The delimiter to split by (default: space)
        
    Returns:
        List of split parts
    """
    return text.split(delimiter)


@tool
def text_join(parts: List[str], delimiter: str = " ") -> str:
    """Join text parts with delimiter.
    
    Args:
        parts: List of text parts
        delimiter: The delimiter to join with (default: space)
        
    Returns:
        Joined text
    """
    return delimiter.join(parts)


@tool
def text_replace(text: str, old: str, new: str) -> str:
    """Replace all occurrences of old with new in text.
    
    Args:
        text: The original text
        old: Text to replace
        new: Replacement text
        
    Returns:
        Text with replacements
    """
    return text.replace(old, new)


text_tool = Tool(
    name="text",
    description="Text manipulation tools",
    func=text_length,
)


# ============ DateTime Tools ============

@tool
def datetime_now(format: str = "%Y-%m-%d %H:%M:%S") -> str:
    """Get the current date and time.
    
    Args:
        format: strftime format string (default: "%Y-%m-%d %H:%M:%S")
        
    Returns:
        Formatted current datetime
    """
    return datetime.now().strftime(format)


@tool
def datetime_format(dt_string: str, input_format: str, output_format: str) -> str:
    """Convert datetime from one format to another.
    
    Args:
        dt_string: The datetime string to convert
        input_format: Current format of the datetime
        output_format: Desired output format
        
    Returns:
        Reformatted datetime string
    """
    dt = datetime.strptime(dt_string, input_format)
    return dt.strftime(output_format)


@tool
def datetime_diff(dt1: str, dt2: str, format: str = "%Y-%m-%d %H:%M:%S") -> Dict[str, int]:
    """Calculate the difference between two datetimes.
    
    Args:
        dt1: First datetime string
        dt2: Second datetime string
        format: Format of both datetimes
        
    Returns:
        Dictionary with days, hours, minutes, seconds difference
    """
    d1 = datetime.strptime(dt1, format)
    d2 = datetime.strptime(dt2, format)
    diff = abs(d2 - d1)
    
    total_seconds = int(diff.total_seconds())
    days = total_seconds // 86400
    hours = (total_seconds % 86400) // 3600
    minutes = (total_seconds % 3600) // 60
    seconds = total_seconds % 60
    
    return {
        "days": days,
        "hours": hours,
        "minutes": minutes,
        "seconds": seconds,
    }


datetime_tool = Tool(
    name="datetime",
    description="Date and time tools",
    func=datetime_now,
)


# ============ All Built-in Tools ============

BUILTIN_TOOLS = [
    echo,
    json_parse,
    json_stringify,
    json_validate,
    add,
    subtract,
    multiply,
    divide,
    power,
    sqrt,
    text_length,
    text_upper,
    text_lower,
    text_split,
    text_join,
    text_replace,
    datetime_now,
    datetime_format,
    datetime_diff,
]


def get_all_builtin_tools() -> List[Tool]:
    """Get all built-in tools as Tool instances."""
    return BUILTIN_TOOLS
