---
title: "MOC: Luau Core & Compiler"
created: "2026-11-03"
type: reference
status: reference
tags:
  - roblox
  - moc
  - luau
---

# MOC: Luau Core & Compiler

## TL;DR
- Domain hub: 8 topics. Most link into the existing [[000 Home|LihFolk]] reference set; 0 are new gap notes in `Knowledge/01_LUAU_CORE_&_COMPILER`.
- Each bullet gives the one-line rule; open the linked note for the full detail.
- Parent: [[Roblox-Dev-Hub]].

## Notes
- [[Luau Type System and Strict Mode|Luau Type System]]: Gradual structural typing: `--!nocheck` < `--!nonstrict` < `--!strict`.
- [[Strict Type Checking|Strict Mode]]: `--!strict` at line 1 enables full inference + errors on unknown globals/fields.
- [[Tables Metatables and OOP|Metatables and OOP]]: Classes = table + `__index` metatable; `setmetatable({}, Class)`.
- [[Luau Garbage Collection and the Memory Model|Garbage Collection]]: Incremental, generational-style collector; you cannot force a full GC (`collectgarbage("count")` only).
- [[Luau Performance and Native Codegen|Native Code Gen]]: Opt in per script with `--!native` or per function with `@native`.
- [[Functions Closures and Upvalues|Closures and Upvalues]]: A closure captures upvalues by reference, so they live as long as the closure does.
- [[Custom Schedulers and Coroutine Patterns|Coroutines]]: Prefer Task Library (`task.spawn`/`task.defer`) over raw `coroutine.resume` for engine work.
- [[Advanced Types - Generics and Type Functions|Generic Functions]]: Syntax: `function f<T>(x: T): T`; type packs: `<T...>`.

## Adjacent Hubs
- [[MOC-Engine-DataModel]]
- [[MOC-Networking-Security]]
- [[MOC-UI-UX]]
- [[MOC-Toolchain-DevOps]]
- [[MOC-Game-Systems]]
- [[MOC-Performance]]
- [[MOC-Monetization-Compliance]]
- [[MOC-Community-Resources]]
