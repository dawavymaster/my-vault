> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, roblox-dev, source/repo]
source: "https://github.com/Kampfkarren/Roblox"
---
# Repo - Kampfkarren Roblox (DataStore2)

**Source:** https://github.com/Kampfkarren/Roblox

## What it is
Kampfkarren's collection of Roblox modules (397 stars). Best known for **DataStore2**, a classic player-data saving module, plus small utility modules. Docs are in `docs/` (mkdocs).

## Key concepts and lessons
- DataStore2 caches data per player and saves on leave / server close, with an 'OrderedBackups' method that keeps every save as a version so data can't be lost by one bad write.
- `docs/guide/gotchas.md` and `docs/advanced/saving_methods.md` are the useful reads.
- Utility modules worth reading for patterns: `LineOfSight`, `Raycast`, `PlayerCleanup`, `TaskScheduler`, `Queue`, `WeakInstanceTable`, `GamePasses`.
- Ships with tests (TestEZ + a MockDataStoreService) and CI using Selene, a good example of testing data code without touching real DataStores.
- Today most new games use [[Repo - ProfileStore]] instead (session locking); DataStore2 is still a good learning reference.

## APIs and patterns
- `DataStore2.Combine(masterKey, ...keys)`: store many values under one key
- `store:Get(default)`, `store:Set(v)`, `store:Increment(n)`, `store:OnUpdate(fn)`

## Snippet (written for this vault, not copied)
```lua
local coins = DataStore2("coins", player)
print(coins:Get(0))
coins:Increment(10)
```

## Skills
- Skill - Data Saving
- Skill - Scripting (Luau)
- Skill - Tooling (Rojo, CI, Testing)

## Related
- [[Repo - ProfileStore]]
- [[Repo - gue-hub (user)]]

## In my existing vault
- Data and Saving
- DataStore Session Locking
- DataStore UpdateAsync
- Selene Linter

Back to Second Brain Home
