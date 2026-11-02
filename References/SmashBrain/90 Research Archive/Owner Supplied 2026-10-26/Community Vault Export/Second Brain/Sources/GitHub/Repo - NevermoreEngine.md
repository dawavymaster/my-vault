> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, roblox-dev, source/repo]
source: "https://github.com/Quenty/NevermoreEngine"
---
# Repo - NevermoreEngine

**Source:** https://github.com/Quenty/NevermoreEngine

## What it is
Quenty's huge library of 280+ reusable packages (installed via npm/pnpm). Powers all Studio Koi Koi games, over a billion play sessions.

## Key concepts and lessons
- Famous packages: **Maid** (clean up connections/instances), **Rx** (reactive streams), **Binder** (attach classes to tagged instances), **Spring** and **AccelTween** (smooth animation math).
- Install per package, e.g. `npm install @quenty/maid`, then sync with Rojo.
- Heavy-duty; great to learn patterns from even if you don't adopt the whole thing.

## APIs and patterns
- Maid:GiveTask(conn)
- Binder with CollectionService tags
- Spring.new(), spring.Target

## Snippet (written for this vault, not copied)
```lua
local maid = Maid.new()
maid:GiveTask(part.Touched:Connect(onTouch))
maid:DoCleaning() -- disconnects everything
```

## Skills
- Skill - Frameworks
- Skill - Scripting (Luau)
- Skill - Animation

## Related
- [[Repo - Knit]]
- [[Repo - Fusion]]
- [[Repo - Rojo]]

## In my existing vault
- Script Memory Leaks
- RBXScriptSignal Connections
- Instance Destroy and Cleanup

Back to Second Brain Home
