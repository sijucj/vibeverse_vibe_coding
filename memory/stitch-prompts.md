---
name: stitch-prompts
description: Google Stitch UI prompts that drive the automatic generation of Tailwind/React components.
metadata:
  type: reference
---

# Stitch Prompts

The project uses **Google Stitch** to turn natural‑language design specifications into ready‑to‑use React components styled with Tailwind CSS. Each prompt lives in this file so the AI‑assistant can surface it quickly when a UI change is requested.

## Prompt Format
```
<Prompt Title>
---
Description: <short sentence describing the UI element>
Goal: <what the component should accomplish / interaction>
Components: <list of sub‑components or elements that must be present>
Styling hints: <any Tailwind utility classes, spacing, colors, or layout guidance>
Example output: <optional – a short snippet of the expected JSX/HTML>
```

---

## 1. Header Navigation Bar
---
Description: Top‑level navigation bar that displays the app logo, a set of primary navigation links, and a user avatar with a dropdown menu.
Goal: Provide quick access to the main sections (Dashboard, Reports, Settings) and allow the user to sign out.
Components:
- Logo (image or SVG)
- Nav links (array of `{label, href}`)
- Avatar with dropdown (profile, logout)
Styling hints: `flex items-center justify-between bg-primary-600 p-4 text-white` and responsive breakpoints (`sm:flex`, `md:hidden`).
Example output:
```tsx
<nav className="flex items-center justify-between bg-primary-600 p-4 text-white">
  <img src="/logo.svg" alt="Vibe" className="h-8 w-auto" />
  <ul className="hidden md:flex space-x-6">
    {navLinks.map(l => <li key={l.href}><a href={l.href}>{l.label}</a></li>)}
  </ul>
  <UserMenu />
</nav>
```

---
## 2. Dashboard Card (Metric Tile)
---
Description: Small rectangular card that displays a metric name, a large numeric value, and an optional trend arrow.
Goal: Show a KPI on the dashboard with a visual cue for upward/downward trends.
Components:
- Title (string)
- Value (number, formatted)
- Trend indicator (optional; up/down arrow with green/red color)
Styling hints: `bg-white rounded-lg shadow p-4 flex flex-col items-start` and `text-2xl font-bold` for the value.
Example output:
```tsx
<div className="bg-white rounded-lg shadow p-4 flex flex-col items-start">
  <span className="text-sm text-gray-500">{title}</span>
  <span className="text-2xl font-bold text-gray-900">{value}</span>
  {trend && (
    <span className={`mt-1 flex items-center ${trend > 0 ? 'text-green-600' : 'text-red-600'}`}>
      {trend > 0 ? '↑' : '↓'} {Math.abs(trend)}%
    </span>
  )}
</div>
```

---
## 3. ChatBox Component
---
Description: Scrollable message list with an input field at the bottom for sending new messages.
Goal: Provide the UI for the real‑time chat widget (see `tasks/active/task-003-chat-widget.md`).
Components:
- Message list (virtualized if many messages)
- Individual message bubble (author, timestamp, content)
- Input area with send button
Styling hints: `flex flex-col h-full` for the container, `overflow-y-auto` for the message list, and `border-t border-gray-200` for the input bar.
Example output:
```tsx
<div className="flex flex-col h-full">
  <div className="flex-1 overflow-y-auto p-4 space-y-3">
    {messages.map(m => (
      <MessageBubble key={m.id} author={m.author} time={m.time} content={m.text} />
    ))}
  </div>
  <div className="flex border-t border-gray-200 p-2">
    <input
      type="text"
      className="flex-1 rounded-md border border-gray-300 px-3 py-2"
      placeholder="Type a message…"
      value={input}
      onChange={e => setInput(e.target.value)}
    />
    <button
      className="ml-2 bg-primary-600 text-white rounded-md px-4 py-2"
      onClick={handleSend}
    >Send</button>
  </div>
</div>
```

---
## 4. Dark‑Mode Toggle
---
Description: Small button (usually in the header) that switches the UI between light and dark themes.
Goal: Persist the user’s theme preference and toggle Tailwind’s `dark:` mode.
Components:
- Icon (sun/moon)
- Click handler that toggles a `data-theme` attribute on `<html>` and writes to `localStorage`
Styling hints: `p-2 rounded hover:bg-gray-200 dark:hover:bg-gray-700` and transition `duration-200`.
Example output:
```tsx
<button
  onClick={toggleTheme}
  className="p-2 rounded hover:bg-gray-200 dark:hover:bg-gray-700 transition duration-200"
>
  {theme === 'dark' ? <SunIcon /> : <MoonIcon />}
</button>
```

---
## 5. Error Boundary Wrapper
---
Description: Higher‑order component that catches React rendering errors and displays a fallback UI.
Goal: Prevent the whole app from crashing when a component throws.
Components:
- `fallback` UI (title, message, retry button)
Styling hints: `bg-red-50 border border-red-200 p-4 rounded` for the fallback.
Example output:
```tsx
class ErrorBoundary extends React.Component {
  state = { hasError: false };
  static getDerivedStateFromError() { return { hasError: true }; }
  render() {
    if (this.state.hasError) {
      return (
        <div className="bg-red-50 border border-red-200 p-4 rounded">
          <h2 className="text-red-800 font-bold">Something went wrong</h2>
          <button onClick={() => window.location.reload()}>Retry</button>
        </div>
      );
    }
    return this.props.children;
  }
}
```

---
## 6. Loading Spinner
---
Description: Small centered spinner used while data is being fetched.
Goal: Give visual feedback during async operations.
Components:
- SVG spinner (spinning circle)
Styling hints: `flex items-center justify-center h-16` and `animate-spin text-primary-600`.
Example output:
```tsx
<div className="flex items-center justify-center h-16">
  <svg className="animate-spin h-6 w-6 text-primary-600" viewBox="0 0 24 24">
    <circle cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4" fill="none" />
  </svg>
</div>
```

---
## 7. Footer Bar
---
Description: Bottom‑aligned bar containing copyright, version, and quick links.
Goal: Provide a consistent site‑wide footer.
Components:
- Text (© 2026 Vibe)
- Version badge (e.g., `v1.2.3`)
- Links (Privacy, Terms)
Styling hints: `flex justify-between items-center bg-gray-100 p-3 text-sm text-gray-600` and responsive `flex-col md:flex-row`.
Example output:
```tsx
<footer className="flex flex-col md:flex-row justify-between items-center bg-gray-100 p-3 text-sm text-gray-600">
  <span>© 2026 Vibe</span>
  <span className="bg-gray-200 rounded px-2 py-1">v1.2.3</span>
  <nav className="space-x-4">
    <a href="/privacy" className="hover:underline">Privacy</a>
    <a href="/terms" className="hover:underline">Terms</a>
  </nav>
</footer>
```

---
# Using These Prompts
- When a developer asks for a UI component, locate the most appropriate prompt above and feed it to the Google Stitch generator.
- If the request is a **variation** (different colors, additional slots, etc.), copy the prompt and modify the “Styling hints” section accordingly.
- Store any newly‑created prompts at the end of this file, preserving the same structure, so future sessions can reuse them.

---
*End of stitch‑prompts.md*