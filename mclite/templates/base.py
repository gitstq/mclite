"""
Project templates for MCLite framework.

These templates provide starting points for different types of MCP servers.
"""

from abc import ABC, abstractmethod
from pathlib import Path
from typing import Dict, List


class TemplateBase(ABC):
    """Base class for project templates."""
    
    name: str = "base"
    description: str = "Base template"
    
    @abstractmethod
    def get_files(self) -> Dict[str, str]:
        """Return a dictionary of filename -> content."""
        pass
    
    def create_project(self, path: Path, project_name: str) -> None:
        """Create the project files at the given path."""
        files = self.get_files()
        
        for filename, content in files.items():
            file_path = path / filename
            file_path.parent.mkdir(parents=True, exist_ok=True)
            
            # Replace placeholders
            content = content.replace("{{PROJECT_NAME}}", project_name)
            content = content.replace("{{PROJECT_NAME_LOWER}}", project_name.lower())
            content = content.replace("{{PROJECT_NAME_UPPER}}", project_name.upper())
            
            file_path.write_text(content)


class BasicTemplate(TemplateBase):
    """Basic MCP server template with simple tools."""
    
    name = "basic"
    description = "Basic MCP server with simple tools"
    
    def get_files(self) -> Dict[str, str]:
        return {
            "src/main.py": '''"""
{{PROJECT_NAME}} - An MCP server built with MCLite
"""

from mclite import MCPServer, tool

server = MCPServer("{{PROJECT_NAME}}", "1.0.0")


@tool
def hello(name: str) -> str:
    """Say hello to someone.
    
    Args:
        name: The name of the person to greet
        
    Returns:
        A greeting message
    """
    return f"Hello, {name}! Welcome to {{PROJECT_NAME}}."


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
''',
            "pyproject.toml": '''[project]
name = "{{PROJECT_NAME_LOWER}}"
version = "1.0.0"
description = "An MCP server built with MCLite"
requires-python = ">=3.10"
dependencies = [
    "mclite>=1.0.0",
]

[project.scripts]
{{PROJECT_NAME_LOWER}} = "src.main:server.run"
''',
            "README.md": '''# {{PROJECT_NAME}}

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
{
  "mcpServers": {
    "{{PROJECT_NAME_LOWER}}": {
      "command": "python",
      "args": ["src/main.py"]
    }
  }
}
```

## Available Tools

- `hello` - Say hello to someone
- `add` - Add two numbers together
''',
            ".gitignore": '''__pycache__/
*.py[cod]
*$py.class
.Python
.env
.venv
venv/
''',
        }


class APITemplate(TemplateBase):
    """API integration server template with HTTP tools."""
    
    name = "api"
    description = "API integration server with HTTP tools"
    
    def get_files(self) -> Dict[str, str]:
        return {
            "src/main.py": '''"""
{{PROJECT_NAME}} - An API integration MCP server
"""

import httpx
from mclite import MCPServer, tool

server = MCPServer("{{PROJECT_NAME}}", "1.0.0")


@tool
async def http_get(url: str) -> str:
    """Make an HTTP GET request.
    
    Args:
        url: The URL to request
        
    Returns:
        The response body as text
    """
    async with httpx.AsyncClient() as client:
        response = await client.get(url)
        return response.text


@tool
async def http_post(url: str, json_data: str) -> str:
    """Make an HTTP POST request with JSON body.
    
    Args:
        url: The URL to request
        json_data: JSON string to send as body
        
    Returns:
        The response body as text
    """
    import json
    async with httpx.AsyncClient() as client:
        response = await client.post(url, json=json.loads(json_data))
        return response.text


@tool
async def http_status(url: str) -> dict:
    """Check the HTTP status of a URL.
    
    Args:
        url: The URL to check
        
    Returns:
        Dictionary with status code and message
    """
    async with httpx.AsyncClient() as client:
        response = await client.get(url)
        return {
            "status_code": response.status_code,
            "ok": response.is_success,
            "url": str(response.url),
        }


if __name__ == "__main__":
    server.run()
''',
            "pyproject.toml": '''[project]
name = "{{PROJECT_NAME_LOWER}}"
version = "1.0.0"
description = "An API integration MCP server"
requires-python = ">=3.10"
dependencies = [
    "mclite>=1.0.0",
    "httpx>=0.25.0",
]

[project.scripts]
{{PROJECT_NAME_LOWER}} = "src.main:server.run"
''',
            "README.md": '''# {{PROJECT_NAME}}

An API integration MCP server built with MCLite.

## Features

- HTTP GET/POST requests
- Status code checking
- JSON support

## Installation

```bash
pip install -e .
```

## Available Tools

- `http_get` - Make HTTP GET requests
- `http_post` - Make HTTP POST requests with JSON
- `http_status` - Check HTTP status of URLs
''',
            ".gitignore": '''__pycache__/
*.py[cod]
.env
.venv
venv/
''',
        }


class DatabaseTemplate(TemplateBase):
    """Database server template with query tools."""
    
    name = "database"
    description = "Database server with query tools"
    
    def get_files(self) -> Dict[str, str]:
        return {
            "src/main.py": '''"""
{{PROJECT_NAME}} - A database MCP server
"""

import sqlite3
from pathlib import Path
from typing import List, Optional

from mclite import MCPServer, tool

server = MCPServer("{{PROJECT_NAME}}", "1.0.0")

# Database path - can be configured via environment variable
DB_PATH = Path.home() / ".mclite" / "{{PROJECT_NAME_LOWER}}.db"


def get_connection():
    """Get a database connection."""
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    return sqlite3.connect(str(DB_PATH))


@tool
def db_query(sql: str) -> List[dict]:
    """Execute a SQL query and return results.
    
    Args:
        sql: The SQL query to execute (SELECT only)
        
    Returns:
        List of rows as dictionaries
    """
    if not sql.strip().upper().startswith("SELECT"):
        raise ValueError("Only SELECT queries are allowed")
    
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(sql)
    
    columns = [desc[0] for desc in cursor.description]
    rows = [dict(zip(columns, row)) for row in cursor.fetchall()]
    
    conn.close()
    return rows


@tool
def db_tables() -> List[str]:
    """List all tables in the database.
    
    Returns:
        List of table names
    """
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
    tables = [row[0] for row in cursor.fetchall()]
    conn.close()
    return tables


@tool
def db_schema(table_name: str) -> List[dict]:
    """Get the schema of a table.
    
    Args:
        table_name: Name of the table
        
    Returns:
        List of column information
    """
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(f"PRAGMA table_info({table_name})")
    columns = [
        {
            "name": row[1],
            "type": row[2],
            "notnull": bool(row[3]),
            "default": row[4],
            "primary_key": bool(row[5]),
        }
        for row in cursor.fetchall()
    ]
    conn.close()
    return columns


if __name__ == "__main__":
    server.run()
''',
            "pyproject.toml": '''[project]
name = "{{PROJECT_NAME_LOWER}}"
version = "1.0.0"
description = "A database MCP server"
requires-python = ">=3.10"
dependencies = [
    "mclite>=1.0.0",
]

[project.scripts]
{{PROJECT_NAME_LOWER}} = "src.main:server.run"
''',
            "README.md": '''# {{PROJECT_NAME}}

A database MCP server built with MCLite.

## Features

- SQLite database operations
- Query execution (SELECT only for safety)
- Schema inspection

## Available Tools

- `db_query` - Execute SQL queries
- `db_tables` - List all tables
- `db_schema` - Get table schema
''',
            ".gitignore": '''__pycache__/
*.py[cod]
*.db
.env
.venv
venv/
''',
        }


class FileTemplate(TemplateBase):
    """File system server template with read/write tools."""
    
    name = "file"
    description = "File system server with read/write tools"
    
    def get_files(self) -> Dict[str, str]:
        return {
            "src/main.py": '''"""
{{PROJECT_NAME}} - A file system MCP server
"""

import os
from pathlib import Path
from typing import List, Optional

from mclite import MCPServer, tool

server = MCPServer("{{PROJECT_NAME}}", "1.0.0")

# Base directory for file operations (can be configured)
BASE_DIR = Path.cwd()


@tool
def file_read(path: str) -> str:
    """Read a file and return its contents.
    
    Args:
        path: Relative path to the file
        
    Returns:
        File contents as string
    """
    file_path = BASE_DIR / path
    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {path}")
    return file_path.read_text()


@tool
def file_write(path: str, content: str) -> str:
    """Write content to a file.
    
    Args:
        path: Relative path to the file
        content: Content to write
        
    Returns:
        Success message
    """
    file_path = BASE_DIR / path
    file_path.parent.mkdir(parents=True, exist_ok=True)
    file_path.write_text(content)
    return f"Successfully wrote {len(content)} characters to {path}"


@tool
def file_list(directory: str = ".") -> List[str]:
    """List files in a directory.
    
    Args:
        directory: Relative path to the directory (default: current)
        
    Returns:
        List of file and directory names
    """
    dir_path = BASE_DIR / directory
    if not dir_path.exists():
        raise FileNotFoundError(f"Directory not found: {directory}")
    return [item.name for item in dir_path.iterdir()]


@tool
def file_exists(path: str) -> bool:
    """Check if a file or directory exists.
    
    Args:
        path: Relative path to check
        
    Returns:
        True if exists, False otherwise
    """
    return (BASE_DIR / path).exists()


@tool
def file_delete(path: str) -> str:
    """Delete a file.
    
    Args:
        path: Relative path to the file
        
    Returns:
        Success message
    """
    file_path = BASE_DIR / path
    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {path}")
    file_path.unlink()
    return f"Successfully deleted {path}"


if __name__ == "__main__":
    server.run()
''',
            "pyproject.toml": '''[project]
name = "{{PROJECT_NAME_LOWER}}"
version = "1.0.0"
description = "A file system MCP server"
requires-python = ">=3.10"
dependencies = [
    "mclite>=1.0.0",
]

[project.scripts]
{{PROJECT_NAME_LOWER}} = "src.main:server.run"
''',
            "README.md": '''# {{PROJECT_NAME}}

A file system MCP server built with MCLite.

## Features

- Read/write files
- List directories
- Check file existence
- Delete files

## Available Tools

- `file_read` - Read file contents
- `file_write` - Write to files
- `file_list` - List directory contents
- `file_exists` - Check if file exists
- `file_delete` - Delete files
''',
            ".gitignore": '''__pycache__/
*.py[cod]
.env
.venv
venv/
''',
        }


# Template registry
TEMPLATES = {
    "basic": BasicTemplate(),
    "api": APITemplate(),
    "database": DatabaseTemplate(),
    "file": FileTemplate(),
}


def get_template(name: str) -> TemplateBase:
    """Get a template by name."""
    if name not in TEMPLATES:
        raise ValueError(f"Unknown template: {name}. Available: {list(TEMPLATES.keys())}")
    return TEMPLATES[name]


def list_templates() -> List[TemplateBase]:
    """List all available templates."""
    return list(TEMPLATES.values())
