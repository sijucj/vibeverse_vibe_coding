---
name: real-time-communication
description: Guidelines for implementing live‑update features (WebSockets, SSE, polling).
metadata:
  type: reference
---

# Real‑Time Communication Guidelines

## Why
Live features (chat, notifications, collaborative editing) must be reliable, performant, and secure. Centralising the pattern prevents duplicated implementations and security regressions.

## How to Apply

1. **WebSocket Server** – Use FastAPI’s `WebSocket` class.
   - Authenticate on connection using the `Authorization` header (JWT).
   - Keep connections alive with a 30‑second ping/pong heartbeat.

2. **Client Helper** – Export a reusable `useWebSocket(url, onMessage)` hook in `packages/ui/src/hooks/useWebSocket.ts`.
   - Auto‑reconnect with exponential back‑off (max 30 s).
   - Expose `send(data)` and `close()` functions.

3. **State Management** – Store streamed data in a **Zustand** slice (`useChatStore`, `useNotifStore`, …).
   - Keep the slice serializable so it can be persisted to `localStorage` during dev.

4. **Security** –
   - Validate incoming messages on the server (Pydantic models).
   - Rate‑limit connections per IP (max 5 simultaneous sockets).

5. **Testing** –
   - Unit test the server handler with `pytest‑asyncio`.
   - Use Cypress `cy.task('wsConnect')` to simulate multiple clients.

## Related Memories
- [[env-setup]] – defines `WEBSOCKET_PING_INTERVAL`.
- [[architecture-decisions]] – chose FastAPI for async support.

---