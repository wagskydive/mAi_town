"""
STT Service — Whisper transcription endpoint
See: docs/technical.md § Module 1: STT Service
Issue: #2
"""
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="STT Service", version="0.1.0")


class TranscribeRequest(BaseModel):
    audio: str  # base64-encoded WAV data


class TranscribeResponse(BaseModel):
    text: str


@app.get("/health")
def health():
    return {"status": "ok", "service": "stt"}


@app.post("/transcribe", response_model=TranscribeResponse)
def transcribe(request: TranscribeRequest):
    # TODO: implement faster-whisper VAD + transcription
    raise HTTPException(status_code=501, detail="Not implemented — see Issue #2")
