---
title: "Boot order without require cycles"
tags: [development, engineering, luau-architecture ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Boot order without require cycles

## SMASH production guidance

A game can load successfully in one test because modules happened to initialize in a favorable order. That is fragile when a new hero or service changes the first require. Separate construction from activation: construction establishes dependencies and immutable definitions; activation connects listeners and begins scheduled work. One composition point should decide when the round service, combat service and data service are ready.

Draw a directed dependency graph from actual imports. A lower-level move catalogue may be shared by combat and UI, while it should not import the round controller. Prefer injected narrow interfaces for optional effects or logging. Do not replace every direct call with a general event bus; that makes ownership and boot failures harder to trace.

The characteristic failure is a listener observing half-initialized state. For example, a spawn callback reads a roster before policy validation finishes, producing a random fallback hero. Another is two modules both believing they own startup, connecting duplicate listeners after a retry. Give startup an explicit state and idempotent completion semantics.

To investigate, record each service's constructed, starting, ready and failed transitions in a controlled test. Intentionally delay one dependency and trigger early join events. Check that pending work is either held with a clear deadline or refused with a useful reason. Compare the first join with later respawns, because only the first can expose a boot race.

Basis: Module reuse is exposed through require. [ModuleScript reference](https://create.roblox.com/docs/reference/engine/classes/ModuleScript). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [Luau architecture](INDEX.md), [Module contracts that isolate combat policy](Module%20contracts%20that%20isolate%20combat%20policy.md), [Lifecycle scopes for characters rounds and effects](Lifecycle%20scopes%20for%20characters%20rounds%20and%20effects.md), [Result events after authoritative mutation](Result%20events%20after%20authoritative%20mutation.md), [Code map](../../SMASH%20Production/Code%20map.md)
