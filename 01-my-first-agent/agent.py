"""The Brain & Loop: Talks to Gemini, calls tools from tools.py, and loops until done."""

import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from tools import TOOLS, TOOL_MAP

# 1. Load secret key from .env & connect to Gemini
load_dotenv()
client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))
MODEL = "gemini-2.5-flash"


def run_agent(user_goal: str, max_steps: int = 10) -> str:
    print(f"\n[GOAL] {user_goal}\n" + "-" * 50)
    messages = [types.Content(role="user", parts=[types.Part.from_text(text=user_goal)])]

    config = types.GenerateContentConfig(
        system_instruction="You are a helpful file agent. Inspect workspace/ first, then complete the user's goal cleanly.",
        tools=TOOLS,
        # Turn off hidden SDK autopilot so we own and see every turn of the loop
        automatic_function_calling=types.AutomaticFunctionCallingConfig(disable=True),
        temperature=0.2,
    )

    # 2. The Agent Loop: Think -> Use Tool -> Observe -> Repeat
    for step in range(1, max_steps + 1):
        res = client.models.generate_content(model=MODEL, contents=messages, config=config)
        messages.append(res.candidates[0].content)

        # If Gemini didn't ask for any tool, we're done!
        if not res.function_calls:
            print(f"\n[FINAL ANSWER]\n{res.text}")
            return res.text

        # 3. Run each requested tool via TOOL_MAP & feed the result back into messages[]
        tool_parts = []
        for call in res.function_calls:
            print(f"[STEP {step}] Calling {call.name}({call.args})")
            fn = TOOL_MAP.get(call.name)
            try:
                result = fn(**call.args) if fn else f"Unknown tool: {call.name}"
            except Exception as err:
                result = f"Tool error: {err}"
            print(f"         -> {str(result)[:100]}")
            tool_parts.append(
                types.Part.from_function_response(name=call.name, response={"result": result})
            )

        messages.append(types.Content(role="user", parts=tool_parts))

    return "Stopped: reached max_steps safety limit."


if __name__ == "__main__":
    goal = input("What should your agent do? ").strip() or (
        "List all files in workspace, read every note, and write a clean Summary.md."
    )
    run_agent(goal)
