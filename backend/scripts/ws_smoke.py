"""WebSocket smoke test — manual verification for `/ws/chat`.

Run against a live dev server:
    uvicorn backend.main:app --reload --port 8000
    python backend/scripts/ws_smoke.py

Requires `pip install websockets`. Prints OK if the JWT handshake, message
round-trip and broadcast work end-to-end.
"""

from __future__ import annotations

import asyncio
import json
import sys
from typing import Any

import jwt
import websockets

BASE = "ws://localhost:8000"
API = "http://localhost:8000"
HTTP = False
try:
    import httpx  # type: ignore
    HTTP = True
except Exception:
    pass


def _token(secret: str, sub: str = "smoke-tester") -> str:
    return jwt.encode({"sub": sub}, secret, algorithm="HS256")


async def run() -> int:
    token = _token("replace-me-with-a-random-32-byte-hex-string", "smoke")
    url = f"{BASE}/ws/chat?token={token}"
    try:
        async with websockets.connect(url, ping_interval=None) as ws:
            payload = json.dumps({"content": "smoke ping"})
            await ws.send(payload)
            raw = await asyncio.wait_for(ws.recv(), timeout=5)
            data = json.loads(raw)
            assert data.get("author") == "smoke", data
            assert data.get("content") == "smoke ping", data
            print("OK: ws handshake + broadcast round-trip succeeded")
            return 0
    except Exception as exc:  # noqa: BLE001
        print(f"FAIL: {exc}", file=sys.stderr)
        print(
            "Hint: ensure the dev server is running and JWT_SECRET_KEY matches the one you sign with.",
            file=sys.stderr,
        )
        return 1


if __name__ == "__main__":
    raise SystemExit(asyncio.run(run()))
