"""
Conversation Orchestrator
Thin pipeline: audio → STT → memory lookup → LLM → TTS → audio output

See: docs/technical.md — Recommended Architecture
Issue: #7
"""
import httpx
from fastapi import FastAPI

app = FastAPI(title="Orchestrator", version="0.1.0")

STT_URL = "http://localhost:8001"
LLM_URL = "http://localhost:8002"
TTS_URL = "http://localhost:8003"
MEMORY_URL = "http://localhost:8004"


@app.get("/health")
def health():
    return {"status": "ok", "service": "orchestrator"}


@app.post("/call")
async def handle_call(character: str, audio_b64: str):
    """
    Main call pipeline — stub.
    1. POST /transcribe  → STT
    2. GET  /memory/...  → Memory
    3. POST /chat        → LLM
    4. POST /speak       → TTS
    5. Return WAV audio
    """
    # TODO: implement pipeline — see Issue #7
    raise NotImplementedError("Orchestrator pipeline not yet implemented")
