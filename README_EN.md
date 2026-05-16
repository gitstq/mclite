<p align="center">
  <img src="https://img.shields.io/badge/MCLite-v1.0.0-blue?style=for-the-badge" alt="Version">
  <img src="https://img.shields.io/badge/Python-3.10+-green?style=for-the-badge" alt="Python">
  <img src="https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge" alt="License">
</p>

<h1 align="center">🚀 MCLite</h1>

<p align="center">
  <strong>Lightweight MCP Server Framework</strong><br>
  <em>Build AI tool servers in minutes, not hours</em>
</p>

<p align="center">
  <a href="README.md">简体中文</a> | 
  <a href="README_EN.md">English</a> | 
  <a href="README_TW.md">繁體中文</a>
</p>

---

## 🎉 Introduction

**MCLite** is a lightweight **MCP (Model Context Protocol)** server framework designed for rapidly building AI tool servers.

### 🎯 Problems We Solve

- ❌ **Complex MCP Protocol**: Using MCP SDK directly requires understanding many low-level concepts
- ❌ **Boilerplate Code**: Every tool needs manual schema definition
- ❌ **Difficult Debugging**: Lack of friendly development tools and logging
- ❌ **Missing Documentation**: Official docs are sparse, high learning curve

### ✨ MCLite Solutions

- ✅ **Zero Configuration**: Create MCP server in one line of code
- ✅ **Decorator API**: Define tools with `@tool` decorator, auto-generate schemas
- ✅ **Built-in Tool Library**: 20+ ready-to-use tool templates
- ✅ **Project Templates**: 4 project templates for quick start
- ✅ **Complete Documentation**: Multi-language docs + rich examples

---

## ✨ Core Features

### 🔧 Decorator-Driven Tool Definition

```python
from mclite import MCPServer, tool

server = MCPServer("my-server")

@tool
def hello(name: str) -> str:
    """Say hello to someone."""
    return f"Hello, {name}!"

server.run()
```

### 📦 Built-in Tool Library

| Category | Tools | Description |
|----------|-------|-------------|
| 📝 Text | `text_upper`, `text_lower`, `text_split` | Text processing tools |
| 🔢 Math | `add`, `subtract`, `multiply`, `divide` | Math operations |
| 📅 DateTime | `datetime_now`, `datetime_format` | Date/time tools |
| 📋 JSON | `json_parse`, `json_stringify` | JSON processing tools |

### 🎨 Project Templates

| Template | Description | Use Case |
|----------|-------------|----------|
| `basic` | Basic server | Quick prototyping |
| `api` | API integration server | HTTP request handling |
| `database` | Database server | SQLite operations |
| `file` | File system server | File read/write operations |

---

## 🚀 Quick Start

### 📋 Requirements

- Python 3.10 or higher
- pip package manager

### 📥 Installation

```bash
# Install with pip
pip install mclite

# Or install from source
git clone https://github.com/gitstq/mclite.git
cd mclite
pip install -e .
```

### 🏃 Run Your First Server

Create `server.py`:

```python
from mclite import MCPServer, tool

server = MCPServer("hello-server", "1.0.0")

@tool
def greet(name: str, formal: bool = False) -> str:
    """Greet someone with a personalized message.
    
    Args:
        name: The person's name
        formal: Use formal greeting style
    """
    if formal:
        return f"Good day, {name}."
    return f"Hey {name}! 👋"

if __name__ == "__main__":
    server.run()
```

Run the server:

```bash
python server.py
```

### 🔗 Connect to Claude Desktop

Edit Claude Desktop config file:

**macOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`  
**Windows**: `%APPDATA%\Claude\claude_desktop_config.json`

```json
{
  "mcpServers": {
    "hello-server": {
      "command": "python",
      "args": ["/path/to/server.py"]
    }
  }
}
```

---

## 📖 Detailed Usage Guide

### Define Tools

```python
from mclite import MCPServer, tool

server = MCPServer("my-server")

# Basic tool
@tool
def add(a: int, b: int) -> int:
    """Add two numbers together."""
    return a + b

# Tool with default parameters
@tool
def search(query: str, limit: int = 10) -> list:
    """Search for items matching the query."""
    return [f"result_{i}" for i in range(limit)]

# Async tool
@tool
async def fetch_data(url: str) -> str:
    """Fetch data from a URL."""
    import httpx
    async with httpx.AsyncClient() as client:
        response = await client.get(url)
        return response.text
```

### Define Resources

```python
from mclite import resource

@resource(uri="config://settings")
def get_settings() -> str:
    """Get application settings."""
    import json
    return json.dumps({"debug": True, "version": "1.0.0"})

server.register_resource(get_settings)
```

### Define Prompts

```python
from mclite import prompt

@prompt
def code_review(code: str, language: str = "python") -> str:
    """Generate a code review prompt."""
    return f"""Please review this {language} code:

```
{code}
```

Focus on code quality, bugs, and improvements."""

server.register_prompt(code_review)
```

### Use Built-in Tools

```python
from mclite import MCPServer
from mclite.tools.builtin import get_all_builtin_tools

server = MCPServer("builtin-server")

# Register all built-in tools
for tool in get_all_builtin_tools():
    server.register_tool(tool)

server.run()
```

### Use CLI to Create Projects

```bash
# Create new project
mclite init my-mcp-server

# Use template
mclite init my-api-server --template api

# List available templates
mclite list-templates

# Generate tool template
mclite new-tool --name my_custom_tool
```

---

## 💡 Design Philosophy & Roadmap

### 🏗️ Design Principles

1. **Simplicity First**: API design follows "principle of least surprise"
2. **Type Safety**: Leverage Python type hints fully
3. **Extensibility**: Plugin architecture supports custom extensions
4. **Developer Experience**: Friendly CLI and debugging tools

### 📅 Roadmap

| Version | Features | Status |
|---------|----------|--------|
| v1.0 | Core framework + built-in tools | ✅ Completed |
| v1.1 | SSE transport support | 🚧 In Progress |
| v1.2 | WebSocket transport support | 📋 Planned |
| v1.3 | Tool marketplace/plugin system | 📋 Planned |
| v2.0 | Visual management interface | 📋 Planned |

---

## 📦 Build & Deployment

### Local Development

```bash
# Install dev dependencies
pip install -e ".[dev]"

# Run tests
pytest

# Format code
black mclite tests

# Type check
mypy mclite
```

### Build & Publish

```bash
# Build wheel package
python -m build

# Upload to PyPI
twine upload dist/*
```

### Docker Deployment

```dockerfile
FROM python:3.11-slim

WORKDIR /app
COPY . .
RUN pip install -e .

CMD ["python", "src/main.py"]
```

---

## 🤝 Contributing

We welcome all forms of contributions!

### How to Contribute

1. 🍴 Fork this repository
2. 🌿 Create a feature branch (`git checkout -b feature/amazing-feature`)
3. 💾 Commit your changes (`git commit -m 'feat: add amazing feature'`)
4. 📤 Push to the branch (`git push origin feature/amazing-feature`)
5. 🎉 Open a Pull Request

### Commit Convention

Use [Conventional Commits](https://www.conventionalcommits.org/):

- `feat:` New feature
- `fix:` Bug fix
- `docs:` Documentation update
- `refactor:` Code refactoring
- `test:` Test related
- `chore:` Build/tool related

---

## 📄 License

This project is licensed under the [MIT License](LICENSE).

---

<p align="center">
  Made with ❤️ by <a href="https://github.com/gitstq">SOLO Agent</a>
</p>
