---
name: task-003-chat-widget
description: Build a real-time chat widget with WebSocket support.
metadata:
  type: project
  status: pending
  created: 2026-06-26
  priority: high
---

# Real-time Chat Widget

## Goal
Add a fully-functional chat interface to the dashboard that displays live messages from multiple users.

## Acceptance Criteria
- [ ] UI component `ChatBox` lives in `packages/ui/src/components/ChatBox.tsx`.
- [ ] Backend endpoint `/ws/chat` streams messages using FastAPI WebSockets.
- [ ] Zustand store `useChatStore` synchronises between tabs.
- [ ] New messages appear instantly for all connected clients.
- [ ] Unit tests for the store and component; Cypress flow covering send/receive.

## Related Files
- `apps/api/src/routes/chat.py`
- `packages/ui/src/components/ChatBox.tsx`
- `packages/ui/src/store/chatStore.ts`

## Notes
- Re-use the existing `WebSocketProvider` from `packages/ui/src/components/WebSocketProvider.tsx`.
- Follow the **real-time-communication** guidelines in `memory/glossary.md`.

---