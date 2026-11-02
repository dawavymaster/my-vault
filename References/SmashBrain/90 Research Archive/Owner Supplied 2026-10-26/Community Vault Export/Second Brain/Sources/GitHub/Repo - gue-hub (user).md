> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, roblox-dev, source/repo]
source: "https://github.com/gue-hub"
---
# Repo - gue-hub (user)

**Source:** https://github.com/gue-hub

## What it is
A freelance Roblox dev's account (open for commissions) with small focused modules: roblox-tycoon-kit, luau-signal, roblox-datastore-safe, dodging-npc. All 0 stars.

## Key concepts and lessons
- roblox-tycoon-kit: plots, droppers, buy buttons, server-authoritative purchases (a solid tycoon architecture outline).
- luau-signal: a BindableEvent replacement that reuses a 'free runner' thread for speed.
- roblox-datastore-safe: session locking, retries, schema migrations, auto-save.
- dodging-npc: a waypoint patroller that dodges incoming projectiles.
- Also a model of a freelance portfolio: small, single-purpose, documented modules.

## APIs and patterns
- signal class pattern
- server-authoritative purchase checks

## Snippet (written for this vault, not copied)
```lua
-- server decides, never trust the client
if data.Cash >= price then data.Cash -= price; unlock(button) end
```

## Skills
- Skill - Game Design
- Skill - NPCs and AI
- Skill - Data Saving
- Skill - Scripting (Luau)

## Related
- [[Repo - ProfileStore]]
- [[Repo - EasyMath]]

## In my existing vault
- Tycoon Genre
- RBXScriptSignal Connections
- Remote Argument Validation

Back to Second Brain Home
