# How the AI Agent Uses an LLM as its "Brain"

This project demonstrates a tiny AI agent that delegates text generation to a Large Language Model (LLM) running behind a simple API. The LLM is the "brain" of the agent: the agent handles I/O, prompt construction, and output formatting, while the LLM performs the language understanding and generation.

Key responsibilities:

- The AI agent (code in `AI_Agent/agent.py`):
  - Accepts a prompt from the user.
  - Sends the prompt to the LLM API (local Ollama API in this project).
  - Receives the model's response and prints only the generated plain text.
  - Contains minimal error handling and helpful messages for beginners.

- The LLM API (Ollama running locally):
  - Hosts the actual model weights and runtime.
  - Processes prompts and returns generated text.
  - Is treated as an external, replaceable component — you can swap models or providers.

Why the LLM is the "brain":

- The LLM contains the learned knowledge and generative capacity. It performs the heavy lifting: interpreting your prompt, producing fluent text, and applying learned patterns.
- The agent is a thin orchestration layer: it prepares prompts, calls the API, and presents results to you. This separation makes the agent simple to understand and easy to extend.

# Step-by-step: Make the project work on your machine

1) Install Python dependencies

Open a terminal and run:

```bash
python -m pip install -r AI_Agent/requirements.txt
```

2) Install Ollama (local LLM runner)

- Download and run the installer you already have: `C:\Users\priya\Downloads\OllamaSetup.exe`.
- Follow the UI prompts to finish installation.

3) Ensure the `ollama` CLI is available

Either add Ollama to PATH or call it by full path. Common install location on Windows is:

```
C:\Users\priya\AppData\Local\Programs\Ollama\ollama.exe
```

To run using the full path (no PATH change):

```powershell
& 'C:\Users\priya\AppData\Local\Programs\Ollama\ollama.exe' pull llama3.2
```

Or add Ollama to your session PATH and run via `ollama`:

```powershell
$env:PATH += ';C:\Users\priya\AppData\Local\Programs\Ollama'
ollama pull llama3.2
```

4) Pull a model into Ollama

Run one of the commands above to pull `llama3.2` (or pick another model available in the Ollama catalog). Pulling downloads the model files but does not necessarily "launch" the model.

5) Run the Python agent

Once the model is pulled, run:

```powershell
python AI_Agent/agent.py
```

- The script will prompt for input — press Enter to use the example prompt.
- The agent sends your prompt to the local Ollama API and prints only the generated text.

6) Troubleshooting

- If the agent raises a connection error about `http://localhost:11434`, make sure Ollama is running. The Ollama desktop app normally manages the local service; try opening the app and starting a model or running `ollama run <model>`.
- If `ollama` is not on PATH, run it via the full path as shown above.
- If you prefer not to install Ollama, tell me and I can adapt the agent to call a remote provider (for example Hugging Face) — note that remote providers require internet access and often an API token.

# Learnings and next steps (suggestions)

- Try modifying the prompt in `AI_Agent/agent.py` to see how small changes affect output.
- Add prompt templates or system messages to guide the model toward specific styles.
- Replace the local model by setting `OLLAMA_MODEL` in the environment or editing the `MODEL` constant in `agent.py`.

---

File: `AI_Agent/EXPLANATION.md` — this contains the explanation and exact commands you can copy-paste to reproduce the setup.
