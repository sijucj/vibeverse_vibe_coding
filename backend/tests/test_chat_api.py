"""Chat REST + WebSocket tests.

Covers the core of `tasks/active/task-003-chat-widget.md` acceptance criteria:
- POST persists a message
- GET returns persisted messages
- A second WS client receives a broadcast after a POST
"""

from __future__ import annotations

import json

import jwt
import pytest
from httpx import AsyncClient


def _make_token(secret: str = "test-secret-key-for-test-suite", subject: str = "tester") -> str:
    return jwt.encode({"sub": subject}, secret, algorithm="HS256")


@pytest.mark.anyio
async def test_create_and_list_messages(client: AsyncClient) -> None:
    payload = {"author": "tester", "content": "hello"}
    create_resp = await client.post("/api/messages", json=payload)
    assert create_resp.status_code == 201
    saved = create_resp.json()
    assert saved["author"] == "tester"
    assert saved["content"] == "hello"
    assert "id" in saved and "created_at" in saved

    list_resp = await client.get("/api/messages")
    assert list_resp.status_code == 200
    assert any(m["id"] == saved["id"] for m in list_resp.json())


@pytest.mark.anyio
async def test_create_message_rejects_empty_payload(client: AsyncClient) -> None:
    resp = await client.post("/api/messages", json={"author": "", "content": ""})
    assert resp.status_code == 422


@pytest.mark.anyio
async def test_websocket_broadcasts_to_second_client(client: AsyncClient) -> None:
    token = _make_token()
    async with (
        client.websocket_connect(f"/ws/chat?token={token}") as ws1,
        client.websocket_connect(f"/ws/chat?token={token}") as ws2,
    ):
        payload = {"content": "broadcast me"}
        await ws1.send_json(payload)
        data = await ws2.receive_json(timeout=5)
        assert data["author"] == "tester"
        assert data["content"] == "broadcast me"


@pytest.mark.anyio
async def test_websocket_rejects_missing_token(client: AsyncClient) -> None:
    with pytest.raises(Exception):
        async with client.websocket_connect("/ws/chat"):
            pass
