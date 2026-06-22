"""
GPU_MANAGER Service stub
POST /gpu/start|stop, GET /gpu/status. See docs/technical.md Module 8. Issue #8
"""
from fastapi import FastAPI, HTTPException

app = FastAPI(title="gpu_manager service", version="0.1.0")

@app.get("/health")
def health():
    return {"status": "ok", "service": "gpu_manager"}
