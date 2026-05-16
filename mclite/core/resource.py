"""
Resource module for MCLite framework.

This module provides the Resource class and @resource decorator for defining MCP resources.
"""

from __future__ import annotations

import inspect
from dataclasses import dataclass
from typing import Any, Callable, Optional


@dataclass
class Resource:
    """
    Represents an MCP resource that can be read by an LLM.
    
    Attributes:
        uri: The URI of the resource (e.g., "file://path/to/file")
        name: A human-readable name for the resource
        description: A description of the resource
        mime_type: The MIME type of the resource content
        func: A function that returns the resource content
    """
    uri: str
    name: str
    description: str = ""
    mime_type: str = "text/plain"
    func: Optional[Callable] = None
    
    async def read(self) -> str:
        """
        Read the resource content.
        
        Returns:
            The resource content as a string
        """
        if self.func is None:
            return ""
        
        result = self.func()
        
        # Handle async functions
        if inspect.iscoroutine(result):
            result = await result
        
        return str(result)


def resource(
    func: Optional[Callable] = None,
    *,
    uri: Optional[str] = None,
    name: Optional[str] = None,
    description: Optional[str] = None,
    mime_type: str = "text/plain"
) -> Callable:
    """
    Decorator to mark a function as an MCP resource.
    
    Args:
        func: The function to decorate
        uri: The URI of the resource
        name: A human-readable name for the resource
        description: A description of the resource
        mime_type: The MIME type of the resource content
        
    Returns:
        A Resource instance or a decorator function
    """
    def decorator(f: Callable) -> Resource:
        resource_uri = uri or f"resource://{f.__name__}"
        resource_name = name or f.__name__
        resource_description = description or inspect.getdoc(f) or f"Resource: {resource_name}"
        
        return Resource(
            uri=resource_uri,
            name=resource_name,
            description=resource_description,
            mime_type=mime_type,
            func=f
        )
    
    if func is not None:
        return decorator(func)
    
    return decorator
