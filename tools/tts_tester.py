#!/usr/bin/env python3
"""
tts_tester.py — TTS Service benchmark tool
Measures: generation time, latency, GPU usage

Usage:
    python tools/tts_tester.py --text "Good afternoon." --voice captain
    python tools/tts_tester.py --batch samples.txt --voice captain

See: docs/technical.md § Module 3: TTS Service
Issue: #4, #17
"""
import argparse
import time
import json
import httpx

TTS_URL = "http://localhost:8003"


def test_single(text: str, voice: str) -> dict:
    start = time.perf_counter()
    resp = httpx.post(f"{TTS_URL}/speak", json={"voice": voice, "text": text}, timeout=30)
    elapsed = time.perf_counter() - start
    resp.raise_for_status()
    audio_bytes = len(resp.content)
    return {
        "text": text,
        "voice": voice,
        "generation_time_s": round(elapsed, 3),
        "audio_bytes": audio_bytes,
        "chars_per_second": round(len(text) / elapsed, 1),
    }


def main():
    parser = argparse.ArgumentParser(description="TTS Service benchmark")
    parser.add_argument("--text", default="Good afternoon, welcome to the drop zone.")
    parser.add_argument("--voice", default="captain")
    parser.add_argument("--batch", help="File with one sentence per line")
    args = parser.parse_args()

    if args.batch:
        with open(args.batch) as f:
            lines = [l.strip() for l in f if l.strip()]
        results = [test_single(line, args.voice) for line in lines]
        times = [r["generation_time_s"] for r in results]
        print(f"\n{'─'*50}")
        print(f"Batch: {len(results)} sentences | Voice: {args.voice}")
        print(f"  avg: {sum(times)/len(times):.3f}s  min: {min(times):.3f}s  max: {max(times):.3f}s")
        print(json.dumps(results, indent=2))
    else:
        result = test_single(args.text, args.voice)
        print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
