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

## 🎉 项目介绍

**MCLite** 是一个轻量级的 **MCP (Model Context Protocol)** 服务器框架，专为快速构建 AI 工具服务器而设计。

### 🎯 解决的痛点

- ❌ **MCP 协议复杂**：直接使用 MCP SDK 需要理解大量底层概念
- ❌ **样板代码多**：每个工具都需要手动定义 schema
- ❌ **调试困难**：缺少友好的开发工具和日志
- ❌ **文档缺失**：官方文档偏少，学习成本高

### ✨ MCLite 的解决方案

- ✅ **零配置启动**：一行代码创建 MCP 服务器
- ✅ **装饰器 API**：用 `@tool` 装饰器定义工具，自动生成 schema
- ✅ **内置工具库**：20+ 开箱即用的工具模板
- ✅ **项目模板**：4 种项目模板快速启动
- ✅ **完整文档**：多语言文档 + 丰富示例

---

## ✨ 核心特性

### 🔧 装饰器驱动的工具定义

```python
from mclite import MCPServer, tool

server = MCPServer("my-server")

@tool
def hello(name: str) -> str:
    """Say hello to someone."""
    return f"Hello, {name}!"

server.run()
```

### 📦 内置工具库

| 类别 | 工具 | 描述 |
|------|------|------|
| 📝 文本 | `text_upper`, `text_lower`, `text_split` | 文本处理工具 |
| 🔢 数学 | `add`, `subtract`, `multiply`, `divide` | 数学运算工具 |
| 📅 时间 | `datetime_now`, `datetime_format` | 日期时间工具 |
| 📋 JSON | `json_parse`, `json_stringify` | JSON 处理工具 |

### 🎨 项目模板

| 模板 | 描述 | 适用场景 |
|------|------|----------|
| `basic` | 基础服务器 | 快速原型开发 |
| `api` | API 集成服务器 | HTTP 请求处理 |
| `database` | 数据库服务器 | SQLite 操作 |
| `file` | 文件系统服务器 | 文件读写操作 |

---

## 🚀 快速开始

### 📋 环境要求

- Python 3.10 或更高版本
- pip 包管理器

### 📥 安装

```bash
# 使用 pip 安装
pip install mclite

# 或从源码安装
git clone https://github.com/gitstq/mclite.git
cd mclite
pip install -e .
```

### 🏃 运行第一个服务器

创建 `server.py` 文件：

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

运行服务器：

```bash
python server.py
```

### 🔗 连接到 Claude Desktop

编辑 Claude Desktop 配置文件：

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

## 📖 详细使用指南

### 定义工具

```python
from mclite import MCPServer, tool

server = MCPServer("my-server")

# 基础工具
@tool
def add(a: int, b: int) -> int:
    """Add two numbers together."""
    return a + b

# 带默认参数的工具
@tool
def search(query: str, limit: int = 10) -> list:
    """Search for items matching the query."""
    return [f"result_{i}" for i in range(limit)]

# 异步工具
@tool
async def fetch_data(url: str) -> str:
    """Fetch data from a URL."""
    import httpx
    async with httpx.AsyncClient() as client:
        response = await client.get(url)
        return response.text
```

### 定义资源

```python
from mclite import resource

@resource(uri="config://settings")
def get_settings() -> str:
    """Get application settings."""
    import json
    return json.dumps({"debug": True, "version": "1.0.0"})

server.register_resource(get_settings)
```

### 定义提示词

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

### 使用内置工具

```python
from mclite import MCPServer
from mclite.tools.builtin import get_all_builtin_tools

server = MCPServer("builtin-server")

# 注册所有内置工具
for tool in get_all_builtin_tools():
    server.register_tool(tool)

server.run()
```

### 使用 CLI 创建项目

```bash
# 创建新项目
mclite init my-mcp-server

# 使用模板
mclite init my-api-server --template api

# 查看可用模板
mclite list-templates

# 生成工具模板
mclite new-tool --name my_custom_tool
```

---

## 💡 设计思路与迭代规划

### 🏗️ 设计理念

1. **简单至上**：API 设计遵循"最小惊讶原则"
2. **类型安全**：充分利用 Python 类型提示
3. **可扩展性**：插件化架构支持自定义扩展
4. **开发体验**：提供友好的 CLI 和调试工具

### 📅 迭代规划

| 版本 | 功能 | 状态 |
|------|------|------|
| v1.0 | 核心框架 + 内置工具 | ✅ 已完成 |
| v1.1 | SSE 传输支持 | 🚧 进行中 |
| v1.2 | WebSocket 传输支持 | 📋 计划中 |
| v1.3 | 工具市场/插件系统 | 📋 计划中 |
| v2.0 | 可视化管理界面 | 📋 计划中 |

---

## 📦 打包与部署指南

### 本地开发

```bash
# 安装开发依赖
pip install -e ".[dev]"

# 运行测试
pytest

# 代码格式化
black mclite tests

# 类型检查
mypy mclite
```

### 构建发布

```bash
# 构建 wheel 包
python -m build

# 上传到 PyPI
twine upload dist/*
```

### Docker 部署

```dockerfile
FROM python:3.11-slim

WORKDIR /app
COPY . .
RUN pip install -e .

CMD ["python", "src/main.py"]
```

---

## 🤝 贡献指南

我们欢迎所有形式的贡献！

### 如何贡献

1. 🍴 Fork 本仓库
2. 🌿 创建特性分支 (`git checkout -b feature/amazing-feature`)
3. 💾 提交更改 (`git commit -m 'feat: add amazing feature'`)
4. 📤 推送分支 (`git push origin feature/amazing-feature`)
5. 🎉 提交 Pull Request

### 提交规范

使用 [Conventional Commits](https://www.conventionalcommits.org/) 规范：

- `feat:` 新功能
- `fix:` 修复 bug
- `docs:` 文档更新
- `refactor:` 代码重构
- `test:` 测试相关
- `chore:` 构建/工具相关

---

## 📄 开源协议

本项目采用 [MIT License](LICENSE) 开源协议。

---

<p align="center">
  Made with ❤️ by <a href="https://github.com/gitstq">SOLO Agent</a>
</p>
