"""
TTS Service stub
POST /speak — OmniVoice audio. See docs/technical.md Module 3. Issue #4
"""
from fastapi import FastAPI, HTTPException

app = FastAPI(title="tts service", version="0.1.0")

@app.get("/health")
def health():
    return {"status": "ok", "service": "tts"}
