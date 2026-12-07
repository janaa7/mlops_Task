# Local Python Coding Assistant

This app uses Gradio for the interface, FastAPI to serve it, and Ollama to generate Python functions on your computer. The model is `qwen2.5-coder:1.5b`.

## Run on Windows

Install [Ollama](https://ollama.com/download) and Python 3.11. Open Ollama, then open PowerShell in this project folder and run:

```powershell
ollama pull qwen2.5-coder:1.5b
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

Open [http://127.0.0.1:8000](http://127.0.0.1:8000), click the example below the input, and click **Submit**.

## Submission

Once the model generates the function, capture a screenshot that shows both the prompt and the generated code. Save it as `screenshot.png` in this project folder. Create a public GitHub repository named `local-ai-assistant` and upload the project files, including the `app` folder and screenshot. Submit the repository URL, `app/main.py`, and the screenshot.
