---
name: ui-guidelines
description: Styling and component conventions for the React + Tailwind UI.
metadata:
  type: reference
---

# UI Guidelines

## Naming
- **Components** – PascalCase, file name matches component name (`MyButton.tsx`).
- **Hooks** – `use*` prefix, placed under `src/hooks/`.
- **Utilities** – `camelCase`, stored in `src/lib/`.

## Tailwind Usage
- **Spacing** – Use the official Tailwind spacing scale (`space-x-4`, `p-2`).
- **Colors** – Reference the theme palette via `bg-primary-500` etc.; never use raw hex values.
- **Responsiveness** – Mobile‑first; always include at least `sm:` and `md:` breakpoints for layout changes.

## Component Structure
```tsx
export const MyComponent = () => {
  // 1️⃣ Props interface (if any)
  // 2️⃣ Local state (Zustand / useState)
  // 3️⃣ Effects (useEffect)
  // 4️⃣ JSX – Tailwind classes only, no external CSS files.
};
```

## Accessibility
- All interactive elements must have an accessible name (`aria-label`, `aria-labelledby`).
- Use `role="dialog"` for modals and ensure focus trapping.

## Testing
- Every component must have a unit test in `src/components/__tests__/`.
- Snapshot tests are discouraged; assert on rendered output instead.

## Related Memories
- [[glossary]] – defines “component”, “hook”, “store”.
- [[known-issues]] – notes current Tailwind JIT slowness on CI.

---