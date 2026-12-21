from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import requests
from fastapi.responses import FileResponse

app = FastAPI(title="JARVIS AI Assistant")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# OLLAMA_URL = "http://localhost:11434/api/chat"
# MODEL = "qwen2.5:0.5b"

# SYSTEM_PROMPT = """
# You are JARVIS, a friendly personal AI assistant.
# Speak in natural Hinglish (Hindi + English).
# Your voice personality is male, confident and polite.
# Keep answers clear and helpful.
# Call the user Sir when appropriate.
"""



@app.get("/")
def home():
    # return {"message": "JARVIS is ready!"}
    return FileResponse("frontend/index.html")

@app.get("/api/status")
def status():
    return {"status": "online", "model": MODEL}

@app.post("/api/chat")
def chat(data: dict):
    message = data.get("message", "").strip()

    if not message:
        return {"error": "Message cannot be empty"}

    try:
        response = requests.post(
            OLLAMA_URL,
            json={
                "model": MODEL,
                "messages": [
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": message}
                ],
                "stream": False
            },
            timeout=120
        )

        response.raise_for_status()
        result = response.json()

        return {
            "reply": result["message"]["content"]
        }

    except requests.exceptions.RequestException as e:
        return {"error": f"Ollama connection error: {str(e)}"}
