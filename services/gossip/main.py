"""
GOSSIP Service stub
POST /gossip — fact to rumour. See docs/technical.md Module 6. Issue #13
"""
from fastapi import FastAPI, HTTPException

app = FastAPI(title="gossip service", version="0.1.0")

@app.get("/health")
def health():
    return {"status": "ok", "service": "gossip"}
