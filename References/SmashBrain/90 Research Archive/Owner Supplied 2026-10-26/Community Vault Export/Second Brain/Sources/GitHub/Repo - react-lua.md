> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, roblox-dev, source/repo]
source: "https://github.com/Roblox/react-lua"
---
# Repo - react-lua

**Source:** https://github.com/Roblox/react-lua

## What it is
Roblox's official translation of React 17 into Luau. Declarative, component-based UI. Roblox uses it for its own app.

## Key concepts and lessons
- Components + state + props; React efficiently updates only what changed.
- Hooks (`useState`, `useEffect`) work like in React.
- Keeps UI state out of the DataModel. Install via Wally `roblox/react` + `roblox/react-roblox`.

## APIs and patterns
- React.createElement
- ReactRoblox.createRoot(container):render(el)
- React.useState

## Snippet (written for this vault, not copied)
```lua
local function Counter()
  local n, setN = React.useState(0)
  return React.createElement("TextButton", { Text = tostring(n), [React.Event.Activated] = function() setN(n+1) end })
end
```

## Skills
- Skill - Frameworks
- Skill - UI and GUI

## Related
- [[Repo - Fusion]]
- [[Repo - jest-roblox]]

## In my existing vault
- UI and Interface

Back to Second Brain Home
