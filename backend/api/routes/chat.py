"""Chat REST + WebSocket routes.

REST:
- `GET  /api/messages` — last 100 messages, for refresh-after-reconnect
  (`memory/known-issues.md` #3).
- `POST /api/messages` — persist + broadcast to all WS clients.

WebSocket:
- `WS /ws/chat?token=<jwt>` — JWT-authenticated, ping/pong heartbeat,
  broadcast to all connected clients. Rules in
  `memory/real-time-communication.md`.
"""

from __future__ import annotations

from fastapi import APIRouter, Depends, Query, WebSocket, WebSocketDisconnect

from backend.api.deps import (
    ChatServiceDep,
    SettingsDep,
    verify_access_token,
)
from backend.api.routes.chat_ws import async_session_factory
from backend.schemas.chat import ChatMessageCreate, ChatMessageResponse
from backend.services.chat import ChatService

router = APIRouter(tags=["chat"])

# In-memory set of active WebSocket connections. Fine for dev/small deploys;
# swap for Redis pub/sub if you scale horizontally. Kept behind the JWT
# handshake so unauthenticated sockets never enter the set.
_connections: set[WebSocket] = set()


@router.get("/messages", response_model=list[ChatMessageResponse])
async def list_messages(service: ChatServiceDep) -> list[ChatMessageResponse]:
    messages = await service.list_recent()
    return [ChatMessageResponse.model_validate(m) for m in messages]


@router.post("/messages", response_model=ChatMessageResponse, status_code=201)
async def create_message(
    payload: ChatMessageCreate,
    service: ChatServiceDep,
) -> ChatMessageResponse:
    message = await service.add_message(payload)
    response = ChatMessageResponse.model_validate(message)
    # Best-effort broadcast: a failure on one socket must not fail the request.
    await _broadcast(response.model_dump(mode="json"))
    return response


async def _broadcast(payload: dict) -> None:
    disconnected: list[WebSocket] = []
    for ws in _connections:
        try:
            await ws.send_json(payload)
        except Exception:
            disconnected.append(ws)
    for ws in disconnected:
        _connections.discard(ws)


@router.websocket("/ws/chat")
async def ws_chat(
    websocket: WebSocket,
    token: str = Query(..., description="HS256 JWT"),
    settings: SettingsDep = Depends(),
) -> None:
    try:
        user = verify_access_token(token, settings)
    except Exception:
        await websocket.close(code=4001, reason="invalid token")
        return

    await websocket.accept()
    _connections.add(websocket)
    try:
        while True:
            # Server trusts the JWT `sub` as the author — clients must not
            # send their own author field (real-time-comm §4).
            data = await websocket.receive_json()
            content = _sanitize_text(data.get("content"))
            if not content:
                continue
            payload = ChatMessageCreate(author=user, content=content)
            async with async_session_factory() as session:
                service = ChatService(session)
                message = await service.add_message(payload)
                await session.commit()
                response = ChatMessageResponse.model_validate(message)
            await _broadcast(response.model_dump(mode="json"))
    except WebSocketDisconnect:
        pass
    finally:
        _connections.discard(websocket)


def _sanitize_text(value: object, max_len: int = 5000) -> str | None:
    if not isinstance(value, str):
        return None
    value = value.strip()
    if not value or len(value) > max_len:
        return None
    return value
