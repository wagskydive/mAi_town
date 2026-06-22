#!/usr/bin/env python3
"""
gpu_dashboard.py — GPU Manager status dashboard
Issue: #8, #17 — stub, implement alongside GPU Manager service
"""
import httpx, json
GPU_URL = "http://localhost:8008"

def main():
    resp = httpx.get(f"{GPU_URL}/gpu/status", timeout=10)
    print(json.dumps(resp.json(), indent=2))

if __name__ == "__main__":
    main()
