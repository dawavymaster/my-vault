> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, roblox-dev, source/repo]
source: "https://github.com/rojo-rbx/rojo"
---
# Repo - Rojo

**Source:** https://github.com/rojo-rbx/rojo

## What it is
Rojo syncs code and models between your file system and Studio so you can use VS Code, Git and real tooling (1,818 stars). Docs at rojo.space/docs.

## Key concepts and lessons
- Work on scripts in VS Code; changes stream into Studio live.
- Version your game with Git. Build/publish from the command line.
- `rojo syncback` pulls instances from a place file back into the project; optional two-way sync in the Studio plugin.
- Pairs with Wally (packages), Selene (lint), StyLua (format), Luau LSP (types).

## APIs and patterns
- `default.project.json` tree mapping
- `rojo serve`, `rojo build -o game.rbxl`

## Snippet (written for this vault, not copied)
```lua
{ "name": "MyGame", "tree": { "$className": "DataModel",
  "ServerScriptService": { "$path": "src/server" } } }
```

## Skills
- Skill - Tooling (Rojo, CI, Testing)

## Related
- [[Repo - place-ci-cd-demo]]
- [[Repo - matyasjay campingsite]]

## In my existing vault
- Rojo
- Rojo Project JSON
- Wally Package Manager
- Selene Linter
- StyLua Formatter
- Luau LSP

Back to Second Brain Home
