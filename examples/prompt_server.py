"""
Example: MCP Server with Prompts

This example demonstrates how to create an MCP server with prompts.
"""

from mclite import MCPServer, tool, prompt

server = MCPServer(
    name="prompt-server",
    version="1.0.0"
)


# Define tools
@tool
def analyze_text(text: str) -> dict:
    """Analyze text and return statistics.
    
    Args:
        text: The text to analyze
        
    Returns:
        Dictionary with text statistics
    """
    words = text.split()
    return {
        "characters": len(text),
        "words": len(words),
        "lines": len(text.split('\n')),
        "average_word_length": sum(len(w) for w in words) / len(words) if words else 0
    }


# Define prompts
@prompt
def code_review(code: str, language: str = "python") -> str:
    """Generate a code review prompt.
    
    Args:
        code: The code to review
        language: Programming language (default: python)
        
    Returns:
        A code review prompt
    """
    return f"""Please review the following {language} code:

```
{code}
```

Focus on:
1. Code quality and readability
2. Potential bugs or issues
3. Performance considerations
4. Best practices and improvements
"""


@prompt
def summarize(text: str, max_points: int = 5) -> str:
    """Generate a summarization prompt.
    
    Args:
        text: Text to summarize
        max_points: Maximum number of bullet points
        
    Returns:
        A summarization prompt
    """
    return f"""Please summarize the following text in at most {max_points} bullet points:

{text}
"""


# Run the server
if __name__ == "__main__":
    server.run()
