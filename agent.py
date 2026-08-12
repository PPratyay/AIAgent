"""
Simple AI agent that calls a local Ollama API to generate plain text.

This script is intentionally minimal and heavily commented so beginners can
understand how it works. It sends a text prompt to a local Ollama model. The
response is parsed and only the generated text is printed (no structured output
is shown to the user).

Usage:
  1. Install dependencies from requirements.txt
    2. Start Ollama and make sure a model is installed
    3. Run: python AI_Agent/agent.py

Notes for beginners:
    - Ollama runs locally on your machine, so there is no internet/DNS dependency.
    - The Ollama API returns JSON; this script extracts the raw text only.
"""

import os
from typing import Final

import requests
from dotenv import load_dotenv

# Try to load variables from a local .env file (optional). This makes it easier
# for beginners to store secrets during development. If you prefer to set the
# environment variable directly, you can skip creating a .env file.
load_dotenv()

# Ollama exposes a local HTTP API on this address by default.
OLLAMA_BASE_URL: Final[str] = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")

# Choose an installed local model. If you do not already have one, a good
# beginner option is `llama3.2` or `mistral`, depending on what you pulled in
# Ollama. If the model does not exist locally, Ollama will return a clear error.
MODEL: Final[str] = os.getenv("OLLAMA_MODEL", "llama3.2")


def generate_text(prompt: str, model: str = MODEL, base_url: str = OLLAMA_BASE_URL) -> str:
    """Send a text prompt to the Ollama API and return plain text.

    Args:
        prompt: The user's input text prompt.
        model: The local Ollama model name.
        base_url: The URL where Ollama is running.

    Returns:
        A string containing only the generated text from the model.
    """

    # Ollama's generate endpoint is simple and returns plain text inside JSON.
    url = f"{base_url.rstrip('/')}/api/generate"

    # `stream` is set to False so we get one final JSON response instead of a
    # stream of chunks. That keeps this beginner example easier to follow.
    payload = {"model": model, "prompt": prompt, "stream": False}

    # Send the POST request. We keep a timeout so the program doesn't hang.
    response = requests.post(url, json=payload, timeout=60)
    response.raise_for_status()

    # The response format can vary:
    #  - Ollama normally returns a dict with a 'response' key
    #  - We also accept 'generated_text' to make the function more flexible
    data = response.json()

    # Typical Ollama case: dict with a 'response' field.
    if isinstance(data, dict) and "response" in data:
        return data["response"]

    # Some APIs use 'generated_text' for the final text field.
    if isinstance(data, dict) and "generated_text" in data:
        return data["generated_text"]

    # If the API returned a plain string, return it directly
    if isinstance(data, str):
        return data

    # Last-resort fallback: return a readable string representation. This
    # ensures the function always returns a string even if the format is
    # unexpected.
    return str(data)


def main() -> None:
    """Main entry point: prompt the user and print only the generated text."""

    print("Simple AI Agent - generate plain text from a local Ollama model")
    print(f"Using model: {MODEL}")
    print("Tip: press Enter to use the example prompt.")

    # Get a prompt from the user; provide a helpful default if empty
    user_prompt = input("Enter your prompt: ").strip()
    if not user_prompt:
        user_prompt = (
            "Write a short, friendly introduction about AI agents for a beginner."
        )

    # Call the API to generate text. The function returns only the text part.
    try:
        generated = generate_text(user_prompt)
    except requests.exceptions.ConnectionError as error:
        raise ConnectionError(
            "Could not connect to Ollama at http://localhost:11434. "
            "Make sure Ollama is installed and running, then try again."
        ) from error
    except requests.exceptions.HTTPError as error:
        raise RuntimeError(
            "Ollama returned an error. Make sure the model exists locally. "
            "Try: ollama pull llama3.2"
        ) from error

    # Print only the generated text (no JSON or metadata)
    print("\n--- Generated text ---\n")
    print(generated.strip())
    print("\n----------------------\n")


if __name__ == "__main__":
    main()
