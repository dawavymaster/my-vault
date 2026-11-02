> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, roblox-dev, source/repo]
source: "https://github.com/Roblox/luau"
---
# Repo - Luau

**Source:** https://github.com/Roblox/luau

## What it is
The Luau language itself (6,022 stars): fast, small, safe, gradually typed, derived from Lua 5.1. Now used beyond Roblox (Alan Wake 2, Farming Simulator 2025). Docs at luau.org.

## Key concepts and lessons
- Gradual typing: add `--!strict` and type annotations to catch bugs before running.
- Performance features: native code generation, fast interpreter, `buffer`, `vector`.
- Backward compatible with Lua 5.1 plus extras: `continue`, compound assignment (`+=`), string interpolation, generalized iteration.
- Your existing wiki already has deep Luau notes; see links.

## APIs and patterns
- `--!strict`
- type annotations
- `@native` attribute

## Snippet (written for this vault, not copied)
```lua
--!strict
local function add(a: number, b: number): number
  return a + b
end
print(`total: {add(2, 3)}`)
```

## Skills
- Skill - Scripting (Luau)
- Skill - Performance

## Related
- [[Repo - Roblox creator-docs]]

## In my existing vault
- Luau
- Luau Language
- Luau Type Checking
- Luau Native Code Generation
- Luau Common Gotchas

Back to Second Brain Home
