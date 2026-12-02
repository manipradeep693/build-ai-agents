"""The MCP Server (USB-C Hub): Exposes local & app tools via @mcp.tool() for ANY AI agent."""

import json
from pathlib import Path
from mcp.server.fastmcp import FastMCP

# 1. Create a named MCP server
mcp = FastMCP("my-app-hub")
WORKSPACE = (Path(__file__).parent / "workspace").resolve()


@mcp.tool()
def list_inbox_emails() -> str:
    """Lists unread messages from the local mock inbox (swap for Gmail API anytime)."""
    inbox = WORKSPACE / "inbox_mock.json"
    if not inbox.exists():
        return "Inbox is empty."
    items = json.loads(inbox.read_text(encoding="utf-8"))
    return "\n".join(f"- [{m['id']}] From {m['from']}: {m['subject']}" for m in items)


@mcp.tool()
def create_notion_task(title: str, priority: str = "medium") -> str:
    """Adds a new task to the local Notion task board (tasks.md)."""
    board = WORKSPACE / "notion_tasks.md"
    WORKSPACE.mkdir(parents=True, exist_ok=True)
    line = f"- [ ] **[{priority.upper()}]** {title}\n"
    with open(board, "a", encoding="utf-8") as f:
        f.write(line)
    return f"Added task to notion_tasks.md: {title} ({priority})"


@mcp.tool()
def read_task_board() -> str:
    """Reads all current tasks from notion_tasks.md."""
    board = WORKSPACE / "notion_tasks.md"
    return board.read_text(encoding="utf-8") if board.exists() else "(no tasks yet)"


if __name__ == "__main__":
    # Runs over standard stdio so any MCP client (Gemini, Claude Desktop, Cursor) can plug in!
    mcp.run()
