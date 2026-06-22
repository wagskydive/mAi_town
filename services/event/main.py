"""
EVENT Service stub
GET /event/current — event context source of truth. See design doc s14. Issue #15
"""
from fastapi import FastAPI, HTTPException

app = FastAPI(title="event service", version="0.1.0")

@app.get("/health")
def health():
    return {"status": "ok", "service": "event"}
