> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, roblox-dev, source/repo]
source: "https://github.com/Roblox/jest-roblox"
---
# Repo - jest-roblox

**Source:** https://github.com/Roblox/jest-roblox

## What it is
Roblox's port of the Jest testing framework (v27) to Luau. Runs inside Roblox, including via Open Cloud Luau Execution on CI.

## Key concepts and lessons
- Write `describe` / `it` / `expect` tests for your modules.
- Install via Wally dev-dependencies (`roblox/jest`, `roblox/jest-globals`) or the Creator Store.
- Used by Roblox for its apps, core scripts and Studio plugins.

## APIs and patterns
- describe, it, expect(x).toBe(y)

## Snippet (written for this vault, not copied)
```lua
local JestGlobals = require(Packages.Dev.JestGlobals)
local it, expect = JestGlobals.it, JestGlobals.expect
it("adds", function() expect(add(2, 2)).toBe(4) end)
```

## Skills
- Skill - Tooling (Rojo, CI, Testing)
- Skill - Bug Fixing and Debugging

## Related
- [[Repo - place-ci-cd-demo]]
- [[Repo - Rojo]]

## In my existing vault
- Testing and QA
- CI for Roblox Projects

Back to Second Brain Home
