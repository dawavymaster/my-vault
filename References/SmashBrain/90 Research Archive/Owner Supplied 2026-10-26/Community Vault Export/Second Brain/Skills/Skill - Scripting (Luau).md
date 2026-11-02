> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, roblox-dev, skill-hub]
---
# Skill - Scripting (Luau)

Writing game logic in Luau, Roblox's typed Lua dialect.

## Key ideas
- Start with the BrawlDev beginner series in order (#1 to #18), then read the Luau repo docs for types and performance.
- Use `local` everywhere, `task.wait()` not `wait()`, and `--!strict` once comfortable.
- Server owns the truth; clients ask through remotes (see [[Skill - Networking and Client-Server]]).
- Where code runs: Script in ServerScriptService (server), LocalScript in StarterPlayerScripts / StarterGui / StarterCharacterScripts (client), ModuleScript for shared code you `require`.
- Prefer events over loops (`Changed`, `GetAttributeChangedSignal`, `ChildAdded`); every `while true do` needs `task.wait()`.
- Cheat sheet: Reference - Luau Quick Reference; when stuck: Reference - Common Bugs and Fixes.

## How-to guides and references
- Guide - DataStore Save System
- Guide - Round System
- Guide - Tools and Combat Hitboxes
- Guide - RemoteEvent Security and Server Validation
- Guide - ProximityPrompts
- Reference - Luau Quick Reference
- Reference - Common Bugs and Fixes
- Reference - Performance Checklist
- Guide - Raycasting and Projectiles
- Guide - CollectionService Tags
- Guide - Mobile and Console Input
- Reference - Roblox Services Cheat Sheet

## Video lessons
- Video - BrawlDev Scripting 01 Studio Basics
- Video - BrawlDev Scripting 02 Printing
- Video - BrawlDev Scripting 03 Data Types
- Video - BrawlDev Scripting 04 Variables
- Video - BrawlDev Scripting 05 Properties
- Video - BrawlDev Scripting 06 Functions
- Video - BrawlDev Scripting 07 Parameters, Math, & Returns
- Video - BrawlDev Scripting 08 If Statements
- Video - BrawlDev Scripting 10 Operators
- Video - BrawlDev Scripting 12 Breaks & Continues
- Video - BrawlDev Scripting 13 Events
- Video - BrawlDev Scripting 14 FindFirstChild & WaitForChild
- Video - BrawlDev Scripting 15 Random
- Video - BrawlDev Scripting 16 Playerstats
- Video - BrawlDev Scripting 17 Tables
- Video - BrawlDev Scripting 18 Final Game

## Sources
- List - awesome-roblox (JodeRBX)
- Repo - Dash
- Repo - JamieFristrom dungeonlife
- Repo - Kampfkarren Roblox (DataStore2)
- Repo - Knit
- Repo - LockpickInteractive (org)
- Repo - Luau
- Repo - NevermoreEngine
- Repo - Roblox creator-docs
- Repo - Roblox-Client-Tracker
- Repo - TabooHarmony roblox-brain
- Repo - griffin-lora rbx-character-controller
- Repo - gue-hub (user)
- Repo - mineblox voxel engine
- Repo - roblox-suite (AI skills)

## Related skills
- [[Skill - Frameworks]]
- [[Skill - Bug Fixing and Debugging]]
- [[Skill - Tooling (Rojo, CI, Testing)]]
- [[Skill - Networking and Client-Server]]

## In my existing vault
- Scripting and Architecture
- Luau
- Luau Language
- Luau Type Checking
- Luau Common Gotchas
- Luau Performance Tips
- ModuleScripts

Back to Second Brain Home
