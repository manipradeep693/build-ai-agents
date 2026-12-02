"""The Hands: Safe, workspace-scoped file actions + TOOL_MAP lookup for agent.py."""

from pathlib import Path

SANDBOX = (Path(__file__).parent / "workspace").resolve()


def _safe_path(name: str) -> Path:
    SANDBOX.mkdir(parents=True, exist_ok=True)
    target = (SANDBOX / name).resolve()
    if not target.is_relative_to(SANDBOX):
        raise ValueError(f"Access denied outside workspace/: {name}")
    return target


def list_files() -> str:
    """Lists every file inside the workspace folder."""
    SANDBOX.mkdir(parents=True, exist_ok=True)
    files = [p.name for p in sorted(SANDBOX.iterdir()) if p.is_file()]
    return "\n".join(files) if files else "(workspace is empty)"


def read_file(name: str) -> str:
    """Reads and returns text from a file inside the workspace folder."""
    path = _safe_path(name)
    if not path.exists():
        return f"Error: '{name}' not found in workspace/."
    return path.read_text(encoding="utf-8")


def write_file(name: str, text: str) -> str:
    """Saves or overwrites text to a file inside the workspace folder."""
    path = _safe_path(name)
    path.write_text(text, encoding="utf-8")
    return f"Saved {len(text)} characters to '{name}'."


# Map tool names -> real Python functions so agent.py can call any tool dynamically
TOOLS = [list_files, read_file, write_file]
TOOL_MAP = {
    "list_files": list_files,
    "read_file": read_file,
    "write_file": write_file,
}
