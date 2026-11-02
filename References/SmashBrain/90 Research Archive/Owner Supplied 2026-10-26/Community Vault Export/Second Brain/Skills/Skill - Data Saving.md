> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, roblox-dev, skill-hub]
---
# Skill - Data Saving

Saving player data safely.

## Key ideas
- Use ProfileStore for new games (session locking, auto-save, no duplication).
- DataStore2 is a good older reference.
- Respect request budgets; never save every second.
- Default choice: Guide - ProfileStore Save System (session locking stops duping). Learn the raw API in Guide - DataStore Save System.
- Always: `pcall` every call, `UpdateAsync` over `SetAsync`, save on PlayerRemoving + `BindToClose`, never save if the load failed.
- Official limits: 4 MB per key value, 50-character key names; budgets scale with player count.

## How-to guides and references
- Guide - ProfileStore Save System
- Guide - DataStore Save System
- Guide - Leaderstats and Leaderboards
- Guide - Obby Checkpoint System
- Guide - Daily Rewards with DataStore

## Video lessons
- Video - BrawlDev Scripting 16 Playerstats

## Sources
- Repo - Kampfkarren Roblox (DataStore2)
- Repo - ProfileStore
- Repo - gue-hub (user)
- Repo - roblox-suite (AI skills)
- Repo - sentinelcore roblox-skills

## Related skills
- [[Skill - Scripting (Luau)]]
- [[Skill - Monetization]]
- [[Skill - Security and Anti-Exploit]]

## In my existing vault
- Data and Saving
- DataStore Session Locking
- DataStore UpdateAsync
- DataStore Request Budgets
- DataStore Limits
- Leaderstats Convention

Back to Second Brain Home
