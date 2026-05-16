"""
Example: Basic MCP Server

This example demonstrates how to create a simple MCP server with MCLite.
"""

from mclite import MCPServer, tool

# Create a server instance
server = MCPServer(
    name="example-server",
    version="1.0.0",
    description="A simple example MCP server"
)


# Define tools using the @tool decorator
@tool
def hello(name: str) -> str:
    """Say hello to someone.
    
    This is a simple greeting tool that returns a personalized
    hello message.
    
    Args:
        name: The name of the person to greet
        
    Returns:
        A greeting message
    """
    return f"Hello, {name}! Welcome to MCLite!"


@tool
def add(a: int, b: int) -> int:
    """Add two numbers together.
    
    Args:
        a: First number
        b: Second number
        
    Returns:
        The sum of a and b
    """
    return a + b


@tool
def greet_with_time(name: str, formal: bool = False) -> str:
    """Greet someone with the current time.
    
    Args:
        name: The name of the person to greet
        formal: Whether to use formal greeting (default: False)
        
    Returns:
        A greeting message with time
    """
    from datetime import datetime
    now = datetime.now().strftime("%H:%M")
    
    if formal:
        return f"Good day, {name}. The time is {now}."
    return f"Hey {name}! It's {now} right now."


# Run the server
if __name__ == "__main__":
    print("Starting MCP server...")
    print(f"Server: {server.name} v{server.version}")
    print(f"Tools: {list(server.tools.keys())}")
    server.run()
