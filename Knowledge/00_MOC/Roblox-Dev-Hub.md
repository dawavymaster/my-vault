---
title: "Roblox Dev Hub"
created: "2026-11-03"
type: reference
status: reference
tags:
  - roblox
  - moc
  - hub
---

# Roblox Dev Hub

## TL;DR
- Root Map of Content for the Roblox development knowledge vault (`Knowledge/`).
- A PARA hub over the existing LihFolk references: 9 domain MOCs plus 9 new gap notes, each with 8 or more wikilinks.
- Project-specific design lives in [[Game-Overview]]. This tree holds general engine knowledge.

## Domains
- [[MOC-Luau-Core]]: Luau Core & Compiler
- [[MOC-Engine-DataModel]]: Engine & DataModel
- [[MOC-Networking-Security]]: Networking, Security & Buffers
- [[MOC-UI-UX]]: UI/UX & Component-Driven Design
- [[MOC-Toolchain-DevOps]]: Frameworks, Toolchain & DevOps
- [[MOC-Game-Systems]]: Game Systems & Algorithms
- [[MOC-Performance]]: Performance Optimization & Profiling
- [[MOC-Monetization-Compliance]]: Monetization, Analytics & Compliance
- [[MOC-Community-Resources]]: Resource Hub & Community

### Project Hubs (this game)
- [[Luau-Architecture-MOC]]: Driftwrights code: standards → modules → tests
- [[Blender-Roblox-Pipeline-MOC]]: Blender → Roblox asset pipeline and budgets

### Imported Libraries
- [[References/LihFolk/00 Start Here|LihFolk]]: Roblox guides (1,333 notes)
- [[References/SmashBrain/00 START HERE|SmashBrain]]: cutscenes, R6 animation, VFX, models, scripting (45k notes)

## Suggested Paths
- **New to the stack:** [[External Tooling - Rojo Wally Selene StyLua|Rojo]] → [[Strict Type Checking|Strict Mode]] → [[Services-and-GetService]] → [[Replication Rules|Replication Model]] → [[RemoteEvents RemoteFunctions and Unreliable Remotes|RemoteEvents and RemoteFunctions]].
- **Shipping secure gameplay:** [[Server Authority and Validation|Server Authoritative Validation]] → [[Rate Limiting and Abuse Prevention|Rate Limiting]] → [[Exploits and Anti-Cheat|Anti Cheat Patterns]] → [[Session Locking and Profile Libraries|Session Locking]].
- **Performance pass:** [[MicroProfiler Guide|MicroProfiler]] → [[Memory Budgets and Leaks|Memory Categories]] → [[Parallel Luau and Actors|Parallel Luau]] → [[Luau Performance and Native Codegen|Native Code Gen]].
