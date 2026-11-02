---
title: "Event subscriptions with explicit ownership"
tags: [development, engineering, luau-architecture ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Event subscriptions with explicit ownership

## SMASH production guidance

Repeatedly connecting the same signal is an easy way to multiply work without changing visible code paths. A HUD reconnects on every spawn, a bot reconnects every target switch, or a tag watcher attaches twice when startup enumeration overlaps a new-object callback. Keep a registry keyed by the precise observed instance and make attachment idempotent.

Subscribe to future additions and enumerate existing candidates through the same attachment function. Validate the required components before attaching. Pair every registration with a removal path that disconnects signals, removes cached state and invalidates queued callbacks. Treat a missing component as an expected lifecycle condition when assets are still loading, rather than an invitation to poll indefinitely.

The failure is often delayed: a single punch works during the first round, but produces several notices after respawning repeatedly. Another variant is a callback retaining the old character and attributing the next death to it. Logging only event names hides this; include scope and instance-generation identifiers while diagnosing.

Exercise add, remove, re-add, destroy-before-ready and close-scope sequences in an isolated harness. Count registered connections rather than judging memory from one screenshot. For CollectionService integrations, also test an object that already has its tag at startup. A clean baseline after teardown is stronger evidence than merely seeing no error in the output.

Basis: CollectionService exposes enumeration and addition/removal signals. [CollectionService reference](https://create.roblox.com/docs/reference/engine/classes/CollectionService). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [Luau architecture](INDEX.md), [Lifecycle scopes for characters rounds and effects](Lifecycle%20scopes%20for%20characters%20rounds%20and%20effects.md), [Result events after authoritative mutation](Result%20events%20after%20authoritative%20mutation.md), [Tag-driven components with validated contracts](Tag-driven%20components%20with%20validated%20contracts.md), [Temporary objects and interruption cleanup](../../../14%20Studio%20Production/Knowledge/Concepts/Temporary%20objects%20and%20interruption%20cleanup.md)

<!-- development:bridge -->
## Cross-discipline consequence

[Memory plateaus after repeated sessions](../../../10%20Optimization%20and%20QA/Development%20Studies/Performance/Memory%20plateaus%20after%20repeated%20sessions.md) — Repeated-cycle growth can reveal retained listeners and stale actor references.
<!-- /development:bridge -->
