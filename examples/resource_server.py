"""
Example: MCP Server with Resources

This example demonstrates how to create an MCP server with resources.
"""

from mclite import MCPServer, tool, resource

server = MCPServer(
    name="resource-server",
    version="1.0.0"
)


# Define tools
@tool
def get_config() -> dict:
    """Get the current configuration.
    
    Returns:
        Configuration dictionary
    """
    return {
        "debug": True,
        "version": "1.0.0",
        "features": ["tools", "resources", "prompts"]
    }


# Define resources
@resource(uri="config://settings")
def settings_resource() -> str:
    """Application settings as JSON."""
    import json
    return json.dumps({
        "app_name": "MCLite Example",
        "version": "1.0.0",
        "debug": True
    }, indent=2)


@resource(uri="info://version")
def version_resource() -> str:
    """Version information."""
    return "MCLite Example Server v1.0.0"


# Run the server
if __name__ == "__main__":
    server.run()
