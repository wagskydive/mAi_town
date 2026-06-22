"""
LLM Service stub
POST /chat — Ollama prompt/response. See docs/technical.md Module 2. Issue #3
"""
from fastapi import FastAPI, HTTPException

app = FastAPI(title="llm service", version="0.1.0")

@app.get("/health")
def health():
    return {"status": "ok", "service": "llm"}
