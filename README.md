# Simple AI Agent (Ollama local API)

This small project demonstrates a minimal Python AI agent that calls an open-source LLM through the local Ollama API and prints only the generated text (no structured JSON).

Files:
- AI_Agent/agent.py — the main, well-commented agent script
- AI_Agent/requirements.txt — Python dependencies
- AI_Agent/.env.example — example environment file

Quick start:

1. Install Ollama:
   - Download it from https://ollama.com and install it on Windows.

2. Pull a model into Ollama:

```bash
ollama pull llama3.2
```

3. Install Python dependencies:

```bash
python -m pip install -r AI_Agent/requirements.txt
```

4. Run the agent:

```bash
python AI_Agent/agent.py
```

Optional: choose a different local model by setting `OLLAMA_MODEL`.

On Windows (PowerShell):

```powershell
$env:OLLAMA_MODEL = "llama3.2"
python AI_Agent/agent.py
```

You can also create a `.env` file at the project root with:

```
OLLAMA_MODEL=llama3.2
OLLAMA_BASE_URL=http://localhost:11434
```

The script will prompt for a text prompt. Press Enter to use the example prompt.

Notes for learning:
- The script uses plain HTTP to call Ollama on your own machine.
- Responses can be different depending on the chosen model; the script extracts only the text portion.
- To try other models, change `OLLAMA_MODEL` in the environment or `.env` file.

If you want, I can also add a second version that uses Hugging Face when internet is available, but for your machine this local Ollama version avoids the DNS problem you hit.
