---
title: "Allocation discipline in repeated combat loops"
tags: [development, engineering, luau-architecture ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Allocation discipline in repeated combat loops

## SMASH production guidance

Repeated combat scans often allocate temporary tables for candidates, filters, hit sets and debug strings. The cost is not only creating them; retained references and cleanup work can extend their lifetime. First identify allocation-heavy loops in a representative scene, then reuse or simplify data structures where ownership is clear. Avoid rewriting readable low-frequency code merely because allocation sounds expensive.

Separate immutable definitions, per-actor working buffers and per-action result records. A buffer reused by one actor must not be shared concurrently with another actor or handed to an asynchronous consumer that expects a stable snapshot. When a result leaves the scope, copy the small needed data or transfer ownership deliberately.

A common regression is clearing a reused hit set while a delayed callback still reads it, allowing duplicate damage. Another is pooling effect instances without resetting attributes, attachments or listeners, causing the next hero's cast to inherit stale state. Pooling should have a complete reset contract and measured benefit; destruction can be safer for infrequent objects.

Investigate allocation counts and memory trends across repeated action bursts followed by idle time. Pair performance measurements with correctness checks for simultaneous casts and cancellation. If reuse introduces difficult lifetime coupling for negligible gain, keep the simpler allocation. The goal is predictable work during combat, not the smallest possible number of temporary tables.

Basis: Luau documents allocation pressure and table optimization. [Luau performance](https://luau.org/performance). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [Luau architecture](INDEX.md), [Profiling by production decision rather than whole script](Profiling%20by%20production%20decision%20rather%20than%20whole%20script.md), [Lifecycle scopes for characters rounds and effects](Lifecycle%20scopes%20for%20characters%20rounds%20and%20effects.md), [Bounded work queues for expensive operations](Bounded%20work%20queues%20for%20expensive%20operations.md), [Temporary objects and interruption cleanup](../../../14%20Studio%20Production/Knowledge/Concepts/Temporary%20objects%20and%20interruption%20cleanup.md)
