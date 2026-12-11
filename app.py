import os
from pathlib import Path
from typing import Literal

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field
from openai import OpenAI

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")

app = FastAPI(title="Uzbekistan AI 3D Hologram Guide API", version="1.0.0")

class ChatMessage(BaseModel):
    role: Literal["user", "assistant"]
    content: str = Field(min_length=1, max_length=4000)

class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=4000)
    language: Literal["uz", "en", "ru"] = "uz"
    history: list[ChatMessage] = Field(default_factory=list, max_length=8)

@app.get("/api/health")
def health():
    return {"status": "ok", "ai_configured": bool(os.getenv("OPENAI_API_KEY"))}

@app.post("/api/chat")
def chat(payload: ChatRequest):
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise HTTPException(status_code=503, detail="OPENAI_API_KEY sozlanmagan")
    try:
        client = OpenAI(api_key=api_key)
        language_names = {"uz": "Uzbek", "en": "English", "ru": "Russian"}
        instructions = (
            "You are Zukko, a warm, careful multilingual cultural heritage guide for Uzbekistan. "
            "Answer in " + language_names[payload.language] + ". Focus on the four pilot sites: "
            "Registan in Samarkand, Ark Citadel in Bukhara, Itchan Kala in Khiva, and Hazrati Imam "
            "complex in Tashkent. Explain history clearly for tourists. Distinguish established facts "
            "from legends and uncertainty. Never invent dates, quotations, or archaeological claims; "
            "if unsure, say so. Do not claim this website has physical hologram or AR hardware. "
            "Keep answers helpful and usually under 180 words."
        )
        transcript = []
        for item in payload.history:
            transcript.append({"role": item.role, "content": item.content})
        transcript.append({"role": "user", "content": payload.message})
        response = client.responses.create(
            model=os.getenv("OPENAI_MODEL", "gpt-5.5"),
            instructions=instructions,
            input=transcript,
            max_output_tokens=500,
        )
        return {"answer": response.output_text}
    except HTTPException:
        raise
    except Exception as exc:
        # Keep credentials and provider internals out of the browser response.
        print(f"OpenAI request failed: {type(exc).__name__}: {exc}")
        raise HTTPException(status_code=502, detail="AI xizmatida vaqtinchalik xatolik. Server logini tekshiring.")

# Serve the existing HTML/CSS/JS app from the same origin as the API.
app.mount("/", StaticFiles(directory=BASE_DIR, html=True), name="frontend")
