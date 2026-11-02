> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, roblox-dev, source/repo]
source: "https://github.com/Roblox/dash"
---
# Repo - Dash

**Source:** https://github.com/Roblox/dash

## What it is
Roblox's collection of core Luau utilities (map, filter, reduce, etc.), like a Lodash for Luau.

## Key concepts and lessons
- Functional table helpers so you don't rewrite loops everywhere.
- Installed with Roblox's rotriever tool; docs at roblox.github.io/dash-internal.

## APIs and patterns
- Dash.map, Dash.filter, Dash.join

## Snippet (written for this vault, not copied)
```lua
local names = Dash.map(players, function(p) return p.Name end)
```

## Skills
- Skill - Scripting (Luau)
- Skill - Frameworks

## Related
- [[Repo - react-lua]]

## In my existing vault
- Luau table Library

Back to Second Brain Home
