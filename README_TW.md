<p align="center">
  <img src="https://img.shields.io/badge/MCLite-v1.0.0-blue?style=for-the-badge" alt="Version">
  <img src="https://img.shields.io/badge/Python-3.10+-green?style=for-the-badge" alt="Python">
  <img src="https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge" alt="License">
</p>

<h1 align="center">🚀 MCLite</h1>

<p align="center">
  <strong>輕量級 MCP 伺服器框架</strong><br>
  <em>幾分鐘內建立 AI 工具伺服器</em>
</p>

<p align="center">
  <a href="README.md">简体中文</a> | 
  <a href="README_EN.md">English</a> | 
  <a href="README_TW.md">繁體中文</a>
</p>

---

## 🎉 專案介紹

**MCLite** 是一個輕量級的 **MCP (Model Context Protocol)** 伺服器框架，專為快速建構 AI 工具伺服器而設計。

### 🎯 解決的痛點

- ❌ **MCP 協定複雜**：直接使用 MCP SDK 需要理解大量底層概念
- ❌ **樣板程式碼多**：每個工具都需要手動定義 schema
- ❌ **除錯困難**：缺少友善的開發工具和日誌
- ❌ **文件缺失**：官方文件偏少，學習成本高

### ✨ MCLite 的解決方案

- ✅ **零配置啟動**：一行程式碼建立 MCP 伺服器
- ✅ **裝飾器 API**：用 `@tool` 裝飾器定義工具，自動產生 schema
- ✅ **內建工具庫**：20+ 開箱即用的工具模板
- ✅ **專案模板**：4 種專案模板快速啟動
- ✅ **完整文件**：多語言文件 + 豐富範例

---

## ✨ 核心特性

### 🔧 裝飾器驅動的工具定義

```python
from mclite import MCPServer, tool

server = MCPServer("my-server")

@tool
def hello(name: str) -> str:
    """向某人打招呼。"""
    return f"Hello, {name}!"

server.run()
```

### 📦 內建工具庫

| 類別 | 工具 | 描述 |
|------|------|------|
| 📝 文字 | `text_upper`, `text_lower`, `text_split` | 文字處理工具 |
| 🔢 數學 | `add`, `subtract`, `multiply`, `divide` | 數學運算工具 |
| 📅 時間 | `datetime_now`, `datetime_format` | 日期時間工具 |
| 📋 JSON | `json_parse`, `json_stringify` | JSON 處理工具 |

### 🎨 專案模板

| 模板 | 描述 | 適用場景 |
|------|------|----------|
| `basic` | 基礎伺服器 | 快速原型開發 |
| `api` | API 整合伺服器 | HTTP 請求處理 |
| `database` | 資料庫伺服器 | SQLite 操作 |
| `file` | 檔案系統伺服器 | 檔案讀寫操作 |

---

## 🚀 快速開始

### 📋 環境需求

- Python 3.10 或更高版本
- pip 套件管理器

### 📥 安裝

```bash
# 使用 pip 安裝
pip install mclite

# 或從原始碼安裝
git clone https://github.com/gitstq/mclite.git
cd mclite
pip install -e .
```

### 🏃 執行第一個伺服器

建立 `server.py` 檔案：

```python
from mclite import MCPServer, tool

server = MCPServer("hello-server", "1.0.0")

@tool
def greet(name: str, formal: bool = False) -> str:
    """向某人發送個人化問候訊息。
    
    Args:
        name: 人名
        formal: 使用正式問候風格
    """
    if formal:
        return f"您好，{name}。"
    return f"嗨 {name}！ 👋"

if __name__ == "__main__":
    server.run()
```

執行伺服器：

```bash
python server.py
```

### 🔗 連接到 Claude Desktop

編輯 Claude Desktop 設定檔：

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

## 📖 詳細使用指南

### 定義工具

```python
from mclite import MCPServer, tool

server = MCPServer("my-server")

# 基礎工具
@tool
def add(a: int, b: int) -> int:
    """將兩個數字相加。"""
    return a + b

# 帶預設參數的工具
@tool
def search(query: str, limit: int = 10) -> list:
    """搜尋符合查詢條件的項目。"""
    return [f"result_{i}" for i in range(limit)]

# 非同步工具
@tool
async def fetch_data(url: str) -> str:
    """從 URL 獲取資料。"""
    import httpx
    async with httpx.AsyncClient() as client:
        response = await client.get(url)
        return response.text
```

### 定義資源

```python
from mclite import resource

@resource(uri="config://settings")
def get_settings() -> str:
    """取得應用程式設定。"""
    import json
    return json.dumps({"debug": True, "version": "1.0.0"})

server.register_resource(get_settings)
```

### 定義提示詞

```python
from mclite import prompt

@prompt
def code_review(code: str, language: str = "python") -> str:
    """產生程式碼審查提示。"""
    return f"""請審查以下 {language} 程式碼：

```
{code}
```

專注於程式碼品質、錯誤和改進建議。"""

server.register_prompt(code_review)
```

### 使用內建工具

```python
from mclite import MCPServer
from mclite.tools.builtin import get_all_builtin_tools

server = MCPServer("builtin-server")

# 註冊所有內建工具
for tool in get_all_builtin_tools():
    server.register_tool(tool)

server.run()
```

### 使用 CLI 建立專案

```bash
# 建立新專案
mclite init my-mcp-server

# 使用模板
mclite init my-api-server --template api

# 查看可用模板
mclite list-templates

# 產生工具模板
mclite new-tool --name my_custom_tool
```

---

## 💡 設計思路與迭代規劃

### 🏗️ 設計理念

1. **簡單至上**：API 設計遵循「最小驚訝原則」
2. **型別安全**：充分利用 Python 型別提示
3. **可擴展性**：插件架構支援自訂擴展
4. **開發體驗**：提供友善的 CLI 和除錯工具

### 📅 迭代規劃

| 版本 | 功能 | 狀態 |
|------|------|------|
| v1.0 | 核心框架 + 內建工具 | ✅ 已完成 |
| v1.1 | SSE 傳輸支援 | 🚧 進行中 |
| v1.2 | WebSocket 傳輸支援 | 📋 計劃中 |
| v1.3 | 工具市集/插件系統 | 📋 計劃中 |
| v2.0 | 視覺化管理介面 | 📋 計劃中 |

---

## 📦 打包與部署指南

### 本地開發

```bash
# 安裝開發相依套件
pip install -e ".[dev]"

# 執行測試
pytest

# 程式碼格式化
black mclite tests

# 型別檢查
mypy mclite
```

### 建構發布

```bash
# 建構 wheel 套件
python -m build

# 上傳到 PyPI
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

## 🤝 貢獻指南

我們歡迎所有形式的貢獻！

### 如何貢獻

1. 🍴 Fork 本儲存庫
2. 🌿 建立功能分支 (`git checkout -b feature/amazing-feature`)
3. 💾 提交變更 (`git commit -m 'feat: add amazing feature'`)
4. 📤 推送分支 (`git push origin feature/amazing-feature`)
5. 🎉 提交 Pull Request

### 提交規範

使用 [Conventional Commits](https://www.conventionalcommits.org/) 規範：

- `feat:` 新功能
- `fix:` 修復 bug
- `docs:` 文件更新
- `refactor:` 程式碼重構
- `test:` 測試相關
- `chore:` 建構/工具相關

---

## 📄 開源協議

本專案採用 [MIT License](LICENSE) 開源協議。

---

<p align="center">
  Made with ❤️ by <a href="https://github.com/gitstq">SOLO Agent</a>
</p>
