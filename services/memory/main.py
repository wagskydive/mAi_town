"""
MEMORY Service stub
POST /memory/store, GET /memory/user/{name}. See docs/technical.md Module 4. Issue #6
"""
from fastapi import FastAPI, HTTPException

app = FastAPI(title="memory service", version="0.1.0")

@app.get("/health")
def health():
    return {"status": "ok", "service": "memory"}
