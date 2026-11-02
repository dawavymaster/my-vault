> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, roblox-dev, source/repo]
source: "https://github.com/JamieFristrom/dungeonlife"
---
# Repo - JamieFristrom dungeonlife

**Source:** https://github.com/JamieFristrom/dungeonlife

## What it is
Full open-source code of the real Roblox game *Dungeon Life* by Jamie Fristrom (a pro game dev). **Archived on GitHub (read-only, no updates).** Half Lua, half roblox-ts TypeScript, with automated tests.

## Key concepts and lessons
- Honest lesson from the author: tech debt is fine for indies who don't know how long they'll stick with a project.
- What's good: data-driven design (stats/items in tables, not code), automated tests that 'saved my bacon', and stateless mob AI.
- What's not: duplicate code between Hero and Monster classes; mixed Lua/TS.
- A good study target for a complete game structure: server, client, shared, tests.

## APIs and patterns
- roblox-ts (TypeScript compiled to Luau)
- data-driven tables for monsters and items

## Snippet (written for this vault, not copied)
```lua
-- data-driven: stats live in data, code just reads them
local Monsters = { Orc = { hp = 50, dmg = 8 }, Bat = { hp = 10, dmg = 2 } }
```

## Skills
- Skill - Game Design
- Skill - NPCs and AI
- Skill - Scripting (Luau)
- Skill - Tooling (Rojo, CI, Testing)

## Related
- [[Repo - jest-roblox]]
- [[Repo - griffin-lora rbx-character-controller]]

## In my existing vault
- Scripting and Architecture
- Genre Playbooks
- Testing and QA
- Lessons Learned

Back to Second Brain Home
