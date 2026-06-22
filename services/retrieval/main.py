"""
RETRIEVAL Service stub
POST /retrieve — embeddings + vector search. See docs/technical.md Module 5. Issue #14
"""
from fastapi import FastAPI, HTTPException

app = FastAPI(title="retrieval service", version="0.1.0")

@app.get("/health")
def health():
    return {"status": "ok", "service": "retrieval"}
