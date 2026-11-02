---
title: "Memory plateaus after repeated sessions"
tags: [development, performance]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Memory plateaus after repeated sessions

Related: [Discipline index](INDEX.md) · [Pooling costs and retained resources](Pooling%20costs%20and%20retained%20resources.md) · [Long session soak scenarios](Long%20session%20soak%20scenarios.md) · [Temporary objects and interruption cleanup](../../../14%20Studio%20Production/Knowledge/Concepts/Temporary%20objects%20and%20interruption%20cleanup.md)

A single memory reading cannot distinguish a healthy cache from a leak. Define a repeated cycle: join a match, use a known set of abilities, open relevant menus, return, respawn and wait for cleanup. Compare settled readings across cycles and retain the action count. A cache may rise initially and level off; unbounded retained state tends to continue growing.

Roblox's Developer Console provides memory information and comparative snapshots. [Developer Console](https://create.roblox.com/docs/studio/developer-console) Use those categories to guide investigation rather than treating total memory as one interchangeable number. A texture-heavy growth pattern requires different inspection from a rising script heap or instance count. Do not infer a leak merely because the engine does not immediately return every allocation after an effect ends.

For SMASH, test both a single hero repeatedly and several hero changes, since per-character caches may behave differently. Track the number of live callbacks, temporary objects and retained character references where instrumentation exists. Save the starting and ending state with the build revision. If growth persists, isolate one subsystem at a time in a test copy and repeat the same workload. Acceptance should be a stable long-session envelope with correct behavior, not a forced cleanup that deletes resources still owned by another active player or breaks an approved cinematic.

*Evidence: official documentation consulted 2026-10-15; production decisions and validation exercises here are proposed SMASH guidance, not executed tests.*

<!-- development:bridge -->
## Cross-discipline consequence

[Event subscriptions with explicit ownership](../../../08%20Scripting%20and%20APIs/Development%20Studies/Luau%20architecture/Event%20subscriptions%20with%20explicit%20ownership.md) — Repeated-cycle growth can reveal retained listeners and stale actor references.
<!-- /development:bridge -->
