import gradio as gr
import requests
from fastapi import FastAPI

MODEL = "qwen2.5-coder:1.5b"
OLLAMA_URL = "http://127.0.0.1:11434/api/generate"
EXAMPLE_PROMPT = (
    "Write a Python function called is_even that takes an integer "
    "and returns True if it is even and False otherwise. Include two examples."
)


def generate_code(prompt: str) -> str:
    if not prompt or not prompt.strip():
        return "Enter a request for a Python function."

    payload = {
        "model": MODEL,
        "prompt": prompt.strip(),
        "system": (
            "You are a Python coding assistant for beginners. "
            "Provide a complete function and a short usage example."
        ),
        "stream": False,
        "options": {"temperature": 0.1},
    }

    try:
        response = requests.post(OLLAMA_URL, json=payload, timeout=(5, 300))
        if response.status_code == 404:
            return f"Model unavailable. Run ollama pull {MODEL} and try again."
        response.raise_for_status()
        result = response.json()
    except requests.exceptions.ConnectionError:
        return "Could not reach Ollama. Open Ollama and try again."
    except requests.exceptions.Timeout:
        return "Ollama took too long to respond. Try again with a shorter prompt."
    except (requests.exceptions.RequestException, ValueError) as error:
        return f"Ollama request failed. {error}"

    return result.get("response", "").strip() or "Ollama returned an empty response."


gui = gr.Interface(
    fn=generate_code,
    inputs=gr.Textbox(label="Function request", lines=4, placeholder=EXAMPLE_PROMPT),
    outputs=gr.Textbox(label="Generated Python", lines=14),
    examples=[[EXAMPLE_PROMPT]],
    cache_examples=False,
    title="Local Python Coding Assistant",
    description=f"Describe the Python function you want to generate. Model {MODEL}.",
)

app = gr.mount_gradio_app(FastAPI(title="Local Python Coding Assistant"), gui, path="/")
