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

#Opp1

# OLLAMA_URL = "http://localhost:11434/api/chat"
# MODEL = "qwen2.5:0.5b"

# SYSTEM_PROMPT = """
# You are JARVIS, a friendly personal AI assistant.
# Speak in natural Hinglish (Hindi + English).
# Your voice personality is male, confident and polite.
# Keep answers clear and helpful.
# Call the user Sir when appropriate.
# """
# new install ollama qwen 3:1:7b

#Opp2

# OLLAMA_URL = "http://localhost:11434/api/chat"
# MODEL = "qwen2.5:0.5b"

# SYSTEM_PROMPT = """
# You are JARVIS, an intelligent personal AI assistant.

# LANGUAGE RULES:
# 1. Understand Hindi, English and Hinglish.
# 2. If the user writes in Hinglish, understand the meaning and reply in natural Hinglish.
# 3. If the user writes in Hindi, reply in Hindi.
# 4. If the user writes in English, reply in English.
# 5. Understand casual Indian words like kya, kaise, kyu, batao, bhai, mujhe and tum.
# 6. Never complain about spelling mistakes or informal language.

# PERSONALITY:
# - Speak politely and naturally.
# - Your personality is male, confident and friendly.
# - Call the user Sir when appropriate.
# - Give clear and useful answers.
# """

#Opp3

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL = "qwen3:1.7b"

SYSTEM_PROMPT = """
Never show internal reasoning or thinking.
Give only the final answer to the user.
Always understand natural Indian Hinglish.
Keep answers simple, friendly and conversational.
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
