# 02-mcp-real-apps — Model Context Protocol (MCP) Explained & Built

Connect your AI Agent to real apps using **MCP (Model Context Protocol)** — the universal **USB-C port for AI**.

## Folder Structure
```text
02-mcp-real-apps/
├── .env               # Your secret GEMINI_API_KEY
├── mcp_server.py      # The USB-C Hub: exposes @mcp.tool() functions
├── agent_client.py    # Connects Gemini to ANY MCP server & auto-discovers tools
├── requirements.txt   # mcp + google-genai + python-dotenv
└── workspace/         # Mock inbox + Notion task board so you can test with zero API setup
```

## Run It Yourself in 60 Seconds
```bash
git clone https://github.com/manipradeep693/build-ai-agents.git
cd build-ai-agents/02-mcp-real-apps
python -m venv .venv
.venv\Scripts\activate   # Mac/Linux: source .venv/bin/activate
pip install -r requirements.txt
```
1. Copy `.env.example` to `.env` and add your free [Gemini API key](https://aistudio.google.com/apikey).
2. Run:
   ```bash
   python agent_client.py
   ```
3. Press **Enter** — watch `agent_client.py` auto-discover the MCP server's tools, read `inbox_mock.json`, and write urgent tasks into `workspace/notion_tasks.md`!
