"""
CLI module for MCLite framework.

Provides command-line interface for creating and managing MCP servers.
"""

import os
import sys
from pathlib import Path
from typing import Optional

import click
from rich.console import Console
from rich.table import Table

console = Console()


@click.group()
@click.version_option(version="1.0.0", prog_name="mclite")
def main():
    """🚀 MCLite - Lightweight MCP Server Framework"""
    pass


@main.command()
@click.argument("name")
@click.option("--path", "-p", default=".", help="Path to create the project")
@click.option("--template", "-t", default="basic", help="Template to use")
def init(name: str, path: str, template: str):
    """Create a new MCP server project.
    
    NAME is the name of your MCP server.
    """
    project_path = Path(path) / name
    
    if project_path.exists():
        console.print(f"[red]Error: Directory '{project_path}' already exists[/red]")
        sys.exit(1)
    
    # Create project structure
    project_path.mkdir(parents=True)
    (project_path / "src").mkdir()
    
    # Create main file
    main_content = f'''"""
{name} - An MCP server built with MCLite
"""

from mclite import MCPServer, tool

server = MCPServer("{name}", "1.0.0")


@tool
def hello(name: str) -> str:
    """Say hello to someone.
    
    Args:
        name: The name of the person to greet
        
    Returns:
        A greeting message
    """
    return f"Hello, {{name}}! Welcome to {name}."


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


if __name__ == "__main__":
    server.run()
'''
    
    (project_path / "src" / "main.py").write_text(main_content)
    
    # Create pyproject.toml
    pyproject_content = f'''[project]
name = "{name}"
version = "1.0.0"
description = "An MCP server built with MCLite"
requires-python = ">=3.10"
dependencies = [
    "mclite>=1.0.0",
]

[project.scripts]
{name} = "src.main:server.run"
'''
    
    (project_path / "pyproject.toml").write_text(pyproject_content)
    
    # Create README
    readme_content = f'''# {name}

An MCP server built with MCLite.

## Installation

```bash
pip install -e .
```

## Usage

### Run the server

```bash
python src/main.py
```

### Use with Claude Desktop

Add to your Claude Desktop config:

```json
{{
  "mcpServers": {{
    "{name}": {{
      "command": "python",
      "args": ["src/main.py"]
    }}
  }}
}}
```

## Available Tools

- `hello` - Say hello to someone
- `add` - Add two numbers together
'''
    
    (project_path / "README.md").write_text(readme_content)
    
    # Create .gitignore
    gitignore_content = '''__pycache__/
*.py[cod]
*$py.class
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg
.env
.venv
env/
venv/
ENV/
'''
    
    (project_path / ".gitignore").write_text(gitignore_content)
    
    console.print(f"[green]✓ Created MCP server project: {name}[/green]")
    console.print(f"\nNext steps:")
    console.print(f"  cd {name}")
    console.print(f"  pip install mclite")
    console.print(f"  python src/main.py")


@main.command()
@click.option("--name", "-n", help="Name of the tool")
def new_tool(name: Optional[str]):
    """Generate a new tool template."""
    if name is None:
        name = click.prompt("Tool name", default="my_tool")
    
    template = f'''from mclite import tool

@tool
def {name}(param: str) -> str:
    """Description of what this tool does.
    
    Args:
        param: Description of the parameter
        
    Returns:
        Description of the return value
    """
    # Your implementation here
    return f"Result: {{param}}"
'''
    
    console.print(f"[green]Tool template for '{name}':[/green]\n")
    console.print(template)


@main.command()
def list_templates():
    """List available project templates."""
    table = Table(title="Available Templates")
    table.add_column("Name", style="cyan")
    table.add_column("Description")
    
    table.add_row("basic", "Basic MCP server with simple tools")
    table.add_row("api", "API integration server with HTTP tools")
    table.add_row("database", "Database server with query tools")
    table.add_row("file", "File system server with read/write tools")
    
    console.print(table)


@main.command()
@click.argument("file", type=click.Path(exists=True))
def validate(file: str):
    """Validate an MCP server file."""
    console.print(f"[yellow]Validating: {file}[/yellow]")
    
    try:
        # Import the file
        import importlib.util
        spec = importlib.util.spec_from_file_location("server_module", file)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        
        # Find MCPServer instances
        servers = [
            getattr(module, name)
            for name in dir(module)
            if isinstance(getattr(module, name), MCPServer)
        ]
        
        if not servers:
            console.print("[red]No MCPServer instance found[/red]")
            return
        
        for server in servers:
            console.print(f"[green]✓ Server: {server.name} v{server.version}[/green]")
            console.print(f"  Tools: {len(server.tools)}")
            console.print(f"  Resources: {len(server.resources)}")
            console.print(f"  Prompts: {len(server.prompts)}")
            
            # List tools
            if server.tools:
                console.print("\n[bold]Tools:[/bold]")
                for tool in server.tools.values():
                    console.print(f"  - {tool.name}: {tool.description[:50]}...")
    
    except Exception as e:
        console.print(f"[red]Validation failed: {e}[/red]")
        sys.exit(1)


if __name__ == "__main__":
    main()
