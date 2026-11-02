> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, roblox-dev, skill-hub]
---
# Skill - NPCs and AI

Pathfinding NPCs, enemies and AI-assisted creation.

## Key ideas
- PathfindingService + agent parameters; recompute paths when blocked.
- Dungeon Life (JamieFristrom) is a full open-source game with monsters and AI to read.
- Throttle NPC updates for performance.
- Check `path.Status == Enum.PathStatus.Success` after `ComputeAsync` (in `pcall`), handle `Jump` waypoints, and recompute on `path.Blocked`.
- Static NPCs: AnimationController instead of Humanoid (Reference - Performance Checklist).
## How-to guides and references
- Guide - NPC Pathfinding Patrol and Chase

## Sources
- Repo - EasyMath
- Repo - JamieFristrom dungeonlife
- Repo - gue-hub (user)

## Related skills
- [[Skill - Game Design]]
- [[Skill - Performance]]
- [[Skill - AI-Assisted Dev]]

## In my existing vault
- PathfindingService
- Humanoid Basics

Back to Second Brain Home
