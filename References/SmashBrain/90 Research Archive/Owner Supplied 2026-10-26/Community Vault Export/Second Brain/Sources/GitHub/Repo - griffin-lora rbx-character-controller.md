> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, roblox-dev, source/repo]
source: "https://github.com/griffin-lora/rbx-character-controller"
---
# Repo - griffin-lora rbx-character-controller

**Source:** https://github.com/griffin-lora/rbx-character-controller

## What it is
A state-machine character controller for roblox-ts (TypeScript). Tiny repo but a clear pattern.

## Key concepts and lessons
- Each movement mode is a **State** class with `init`, `start`, `stop` (None, Jump, Walk...).
- Controller helpers: `setVelocity`, `isGrounded`, `bounce`, `landed` signal, `setState`.
- Known bug noted in the README: the default ControlModule can stay active; disable it.

## APIs and patterns
- state machine pattern

## Snippet (written for this vault, not copied)
```lua
local states = {}
states.Jump = { start = function(c) c:bounce(50) end }
local function setState(c, name) c.state = name; states[name].start(c) end
```

## Skills
- Skill - Player Movement and Character Controllers
- Skill - Scripting (Luau)

## Related
- [[Repo - cc humanoidless character controller]]
- [[Gist - ImXirvin Movement Controller]]

## In my existing vault
- Character Controller Library
- Humanoid Jump

Back to Second Brain Home
