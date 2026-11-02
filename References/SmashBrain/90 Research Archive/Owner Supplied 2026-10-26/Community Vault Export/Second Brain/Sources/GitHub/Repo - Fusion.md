> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, roblox-dev, source/repo]
source: "https://github.com/dphfox/Fusion"
---
# Repo - Fusion

**Source:** https://github.com/dphfox/Fusion

## What it is
Fusion: a reactive Luau UI/state library (807 stars). Build UI from state values that update automatically. On-rails tutorial at elttob.uk/Fusion.

## Key concepts and lessons
- Reactive state: `Value`, `Computed`, `Observer`; UI updates when state changes.
- Declarative instance creation with `New` / `Children` / `OnEvent`.
- Animated values with `Tween` and `Spring`.
- Scopes handle cleanup so UI doesn't leak.

## APIs and patterns
- scope:Value(), scope:Computed(), scope:New"TextLabel"{...}

## Snippet (written for this vault, not copied)
```lua
local count = scope:Value(0)
scope:New "TextLabel" { Text = scope:Computed(function(use) return "Coins: "..use(count) end) }
```

## Skills
- Skill - Frameworks
- Skill - UI and GUI

## Related
- [[Repo - react-lua]]
- [[Repo - TopbarPlus]]

## In my existing vault
- UI and UX
- UI and Interface

Back to Second Brain Home
