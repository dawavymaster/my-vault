> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, roblox-dev, skill-hub]
---
# Skill - Networking and Client-Server

Remotes and replication.

## Key ideas
- Never trust the client: validate every RemoteEvent argument and rate-limit.
- red (dig1t) and similar libraries wrap remotes with typed events.
- Network ownership decides who simulates physics.
- RemoteEvent = reliable and ordered (throttled messages are delayed); UnreliableRemoteEvent = may drop (cosmetics only). Avoid `InvokeClient`.
- Replicate state with attributes on shared objects; clients listen with `GetAttributeChangedSignal` (see Guide - Round System).

## How-to guides and references
- Guide - Round System
- Guide - Tools and Combat Hitboxes
- Guide - RemoteEvent Security and Server Validation
- Reference - Common Bugs and Fixes
- Guide - Raycasting and Projectiles
- Reference - Roblox Services Cheat Sheet

## Sources
- Repo - Knit
- Repo - cc humanoidless character controller
- Repo - red (event library)
- Repo - sentinelcore roblox-skills

## Related skills
- [[Skill - Security and Anti-Exploit]]
- [[Skill - Scripting (Luau)]]
- [[Skill - Vehicles and Chassis]]

## In my existing vault
- RemoteEvents
- Remote Argument Validation
- Rate Limiting Remotes
- Networking and Security

Back to Second Brain Home
