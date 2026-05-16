"""
Prompt module for MCLite framework.

This module provides the Prompt class and @prompt decorator for defining MCP prompts.
"""

from __future__ import annotations

import inspect
from dataclasses import dataclass, field
from typing import Any, Callable, Dict, List, Optional


@dataclass
class PromptArgument:
    """Represents an argument for a prompt."""
    name: str
    description: str = ""
    required: bool = True


@dataclass
class Prompt:
    """
    Represents an MCP prompt template.
    
    Attributes:
        name: The name of the prompt
        description: A description of what the prompt does
        func: The function that generates the prompt content
        arguments: List of prompt arguments
    """
    name: str
    description: str
    func: Callable
    arguments: List[PromptArgument] = field(default_factory=list)
    
    async def render(self, **kwargs) -> List[Dict[str, str]]:
        """
        Render the prompt with the given arguments.
        
        Args:
            **kwargs: Keyword arguments for the prompt
            
        Returns:
            A list of message dictionaries
        """
        result = self.func(**kwargs)
        
        # Handle async functions
        if inspect.iscoroutine(result):
            result = await result
        
        # Convert to message format
        if isinstance(result, str):
            return [{"role": "user", "content": result}]
        elif isinstance(result, list):
            return result
        else:
            return [{"role": "user", "content": str(result)}]


def prompt(
    func: Optional[Callable] = None,
    *,
    name: Optional[str] = None,
    description: Optional[str] = None
) -> Callable:
    """
    Decorator to mark a function as an MCP prompt.
    
    Args:
        func: The function to decorate
        name: Optional custom name for the prompt
        description: Optional custom description for the prompt
        
    Returns:
        A Prompt instance or a decorator function
    """
    def decorator(f: Callable) -> Prompt:
        prompt_name = name or f.__name__
        prompt_description = description or inspect.getdoc(f) or f"Prompt: {prompt_name}"
        
        # Extract arguments from function signature
        arguments = []
        sig = inspect.signature(f)
        for param_name, param in sig.parameters.items():
            arguments.append(PromptArgument(
                name=param_name,
                description=f"Argument: {param_name}",
                required=param.default is inspect.Parameter.empty
            ))
        
        return Prompt(
            name=prompt_name,
            description=prompt_description,
            func=f,
            arguments=arguments
        )
    
    if func is not None:
        return decorator(func)
    
    return decorator
