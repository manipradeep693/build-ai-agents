"""The MCP Agent Client: Connects Gemini to ANY MCP server and auto-discovers its tools."""

import asyncio
import os
import sys
from pathlib import Path
from dotenv import load_dotenv
from google import genai
from google.genai import types
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

load_dotenv()
client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))
MODEL = "gemini-2.5-flash"
SERVER_SCRIPT = str(Path(__file__).parent / "mcp_server.py")


async def run_mcp_agent(user_goal: str, max_steps: int = 8) -> str:
    server_params = StdioServerParameters(command=sys.executable, args=[SERVER_SCRIPT])

    async with stdio_client(server_params) as (read_stream, write_stream):
        async with ClientSession(read_stream, write_stream) as session:
            await session.initialize()

            # 1. Auto-discover every tool from the MCP server (no manual TOOL_MAP!)
            mcp_tools = await session.list_tools()
            declarations = [
                types.FunctionDeclaration(
                    name=t.name,
                    description=t.description or "",
                    parameters_json_schema=t.inputSchema,
                )
                for t in mcp_tools.tools
            ]
            print(f"Connected to MCP server! Discovered tools: {[t.name for t in mcp_tools.tools]}")

            messages = [types.Content(role="user", parts=[types.Part.from_text(text=user_goal)])]
            config = types.GenerateContentConfig(
                system_instruction="You are an autonomous assistant connected to tools over MCP.",
                tools=[types.Tool(function_declarations=declarations)],
                automatic_function_calling=types.AutomaticFunctionCallingConfig(disable=True),
                temperature=0.2,
            )

            # 2. The exact same Agent Loop — now calling remote MCP tools!
            for step in range(1, max_steps + 1):
                res = client.models.generate_content(model=MODEL, contents=messages, config=config)
                messages.append(res.candidates[0].content)

                if not res.function_calls:
                    print(f"\n[FINAL ANSWER]\n{res.text}")
                    return res.text

                tool_parts = []
                for call in res.function_calls:
                    print(f"[STEP {step} -> MCP] {call.name}({call.args})")
                    mcp_res = await session.call_tool(call.name, arguments=call.args or {})
                    text_out = "\n".join(c.text for c in mcp_res.content if hasattr(c, "text"))
                    print(f"             <- {text_out[:120]}")
                    tool_parts.append(
                        types.Part.from_function_response(name=call.name, response={"result": text_out})
                    )
                messages.append(types.Content(role="user", parts=tool_parts))

    return "Stopped: reached max_steps."


if __name__ == "__main__":
    goal = input("Ask your MCP agent: ").strip() or (
        "Check my inbox emails, create Notion tasks for anything urgent, and summarize my task board."
    )
    asyncio.run(run_mcp_agent(goal))
