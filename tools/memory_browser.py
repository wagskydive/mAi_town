#!/usr/bin/env python3
"""
memory_browser.py — Browse and inspect conversation memory

Usage:
    python tools/memory_browser.py --user Alex
    python tools/memory_browser.py --list-users
    python tools/memory_browser.py --user Alex --character Captain

See: docs/technical.md § Module 4: Memory Service
Issue: #6, #17
"""
import argparse
import json
import httpx

MEMORY_URL = "http://localhost:8004"


def list_users():
    resp = httpx.get(f"{MEMORY_URL}/memory/users", timeout=10)
    resp.raise_for_status()
    return resp.json()


def get_user_memory(user: str, character: str = None):
    url = f"{MEMORY_URL}/memory/user/{user}"
    if character:
        url += f"?character={character}"
    resp = httpx.get(url, timeout=10)
    resp.raise_for_status()
    return resp.json()


def main():
    parser = argparse.ArgumentParser(description="Memory browser")
    parser.add_argument("--user", help="User name to inspect")
    parser.add_argument("--character", help="Filter by character")
    parser.add_argument("--list-users", action="store_true")
    args = parser.parse_args()

    if args.list_users:
        print(json.dumps(list_users(), indent=2))
    elif args.user:
        print(json.dumps(get_user_memory(args.user, args.character), indent=2))
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
