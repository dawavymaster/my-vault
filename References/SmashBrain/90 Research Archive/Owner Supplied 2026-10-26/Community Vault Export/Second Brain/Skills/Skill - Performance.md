> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, roblox-dev, skill-hub]
---
# Skill - Performance

Keeping games fast on phones.

## Key ideas
- MicroProfiler and Script Profiler before optimizing.
- StreamingEnabled for big maps; anchor static parts; fewer unions and lights.
- Parallel Luau / native codegen for heavy math.
- Measure before fixing: MicroProfiler (Ctrl+Alt+F6) and the Developer Console (F9). Then run Reference - Performance Checklist.
- Biggest wins: anchor static parts, StreamingEnabled, client-side tweens/VFX, fewer per-frame remotes, AnimationController for static NPCs.

## How-to guides and references
- Guide - Tweening UI
- Guide - Pet Follow System
- Reference - Performance Checklist
- Guide - NPC Pathfinding Patrol and Chase
- Guide - CollectionService Tags
- Guide - Beam and Trail VFX

## Video lessons
- Video - BONES Roblox Studio Building Basics
- Video - SmartyRBX Ultimate Blender Modeling Guide

## Sources
- Gist - BomberFish Perlin Terrain
- Gist - stravant Terrain Generator
- Repo - Luau
- Repo - Roblox creator-docs
- Repo - TweenPlus
- Repo - cc humanoidless character controller
- Repo - mineblox voxel engine

## Related skills
- [[Skill - Map Building]]
- [[Skill - Scripting (Luau)]]
- [[Skill - Bug Fixing and Debugging]]

## In my existing vault
- Performance and Optimization
- MicroProfiler
- Script Profiler
- StreamingEnabled
- Luau Parallel Luau and Actors
- Luau Native Code Generation
- Luau Performance Tips

Back to Second Brain Home
