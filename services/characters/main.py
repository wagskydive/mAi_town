"""
CHARACTERS Service stub
GET /character/{name} — character profiles. See docs/technical.md Module 7. Issue #5
"""
from fastapi import FastAPI, HTTPException

app = FastAPI(title="characters service", version="0.1.0")

@app.get("/health")
def health():
    return {"status": "ok", "service": "characters"}
