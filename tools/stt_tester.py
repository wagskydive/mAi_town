#!/usr/bin/env python3
"""
stt_tester.py — STT Service test runner
Drop WAV files in tests/stt/ and verify transcripts.

Usage:
    python tools/stt_tester.py tests/stt/
    python tools/stt_tester.py tests/stt/hello.wav

See: docs/technical.md § Module 1: STT Service
Issue: #2, #17
"""
import argparse
import base64
import json
import time
from pathlib import Path
import httpx

STT_URL = "http://localhost:8001"


def transcribe_file(wav_path: Path) -> dict:
    audio_b64 = base64.b64encode(wav_path.read_bytes()).decode()
    start = time.perf_counter()
    resp = httpx.post(f"{STT_URL}/transcribe", json={"audio": audio_b64}, timeout=60)
    elapsed = time.perf_counter() - start
    resp.raise_for_status()
    return {
        "file": wav_path.name,
        "transcript": resp.json().get("text", ""),
        "latency_s": round(elapsed, 3),
    }


def main():
    parser = argparse.ArgumentParser(description="STT Service test runner")
    parser.add_argument("path", help="WAV file or directory of WAV files")
    args = parser.parse_args()

    target = Path(args.path)
    files = list(target.glob("*.wav")) if target.is_dir() else [target]

    if not files:
        print("No WAV files found.")
        return

    results = []
    for f in files:
        print(f"Transcribing {f.name}...")
        try:
            results.append(transcribe_file(f))
        except Exception as e:
            results.append({"file": f.name, "error": str(e)})

    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
