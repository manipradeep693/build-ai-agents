# my-first-agent

Clean, zero-framework Python AI Agent from **Video 2: Build Your First AI Agent (Folder Structure, Live Code & Data Flow)**.

## Folder Structure
```text
my-first-agent/
├── .env              # Your secret GEMINI_API_KEY (never commit!)
├── tools.py          # The Hands (list_files, read_file, write_file + TOOL_MAP)
├── agent.py          # The Brain & Loop (talks to Gemini & executes tools)
├── requirements.txt  # Minimal dependencies (google-genai + python-dotenv)
└── workspace/        # Safe sandbox folder where the agent works
```

## Run It Yourself in 60 Seconds

```bash
git clone https://github.com/manipradeep693/build-ai-agents.git
cd build-ai-agents/01-my-first-agent
python -m venv .venv

# Windows:
.venv\Scripts\activate
# Mac / Linux:
# source .venv/bin/activate

pip install -r requirements.txt
```

1. Copy `.env.example` to `.env` and add your free API key from [Google AI Studio](https://aistudio.google.com/apikey).
2. Run the agent:
   ```bash
   python agent.py
   ```
3. Press **Enter** to let it read `workspace/meeting_notes.txt` & `workspace/random_todos.md` and generate `workspace/Summary.md` automatically!
