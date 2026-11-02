---
title: "Engineering Exercises - Sources"
date: 2026-10-24
tags: ["smash", "engineering", "sources", "studio-practice"]
status: source-catalog
implementation_tested: false
---

# Engineering Exercises - Sources

Reviewed October 25, 2026 UTC (October 24 local project date). Unknown authors or publication dates remain unknown. API pages can change; recheck their current contract before implementation. Video/audio playback and runtime implementation were not performed.

## Union and Intersection Types

- Source: [Luau](https://luau.org/types/unions-and-intersections/)
- Author: Not individually identified
- Published: Not stated; living documentation
- Review mode: documentation body reviewed.
- Reviewed scope: Tagged table unions, refinement, and intersection constraints.
- Used by: [Two abilities spending the same resource](01%20Two%20abilities%20spending%20the%20same%20resource.md) · [Compiling move definitions before play](04%20Compiling%20move%20definitions%20before%20play.md).

## RunService

- Source: [Roblox](https://create.roblox.com/docs/reference/engine/classes/RunService)
- Author: Not individually identified
- Published: Not stated; living documentation
- Review mode: relevant official Markdown API descriptions reviewed.
- Reviewed scope: PreSimulation timing, physics boundary, Rollback mode qualification; not every API member.
- Used by: [Same-step interrupt arbitration](02%20Same-step%20interrupt%20arbitration.md) · [Release from rotating supports and gravity](12%20Release%20from%20rotating%20supports%20and%20gravity.md).

## UnreliableRemoteEvent

- Source: [Roblox](https://create.roblox.com/docs/reference/engine/classes/UnreliableRemoteEvent)
- Author: Not individually identified
- Published: Not stated; living documentation
- Review mode: official Markdown class description reviewed.
- Reviewed scope: Unordered unreliable delivery and suitability for replaceable transient values.
- Used by: [Charge release across round boundaries](03%20Charge%20release%20across%20round%20boundaries.md) · [Late-join snapshots with a gap recovery path](18%20Late-join%20snapshots%20with%20a%20gap%20recovery%20path.md).

## Data store versioning, listing, and caching

- Source: [Roblox](https://create.roblox.com/docs/cloud-services/data-stores/versioning-listing-and-caching)
- Author: Not individually identified
- Published: Not stated; living documentation
- Review mode: documentation body reviewed.
- Reviewed scope: Version backup behavior, snapshots, namespace identity, read caching, and serialization.
- Used by: [Mixed-version profile migration with dual readers](05%20Mixed-version%20profile%20migration%20with%20dual%20readers.md) · [Catalog identity remap without lost ownership](06%20Catalog%20identity%20remap%20without%20lost%20ownership.md).

## Scaling Tools for Millions of Assets for Horizon Forbidden West

- Source: [Guerrilla Games](https://www.guerrilla-games.com/read/scaling-tools-for-millions-of-assets-for-horizon-forbidden-west)
- Author: David Marcelis
- Published: 2023-05-02
- Review mode: publication abstract reviewed; presentation not reviewed.
- Reviewed scope: Metadata residency and streamed content in the publication summary. Presentation extraction was attempted but is not counted as reviewed.
- Used by: [Catalog identity remap without lost ownership](06%20Catalog%20identity%20remap%20without%20lost%20ownership.md).

## Studio plugins

- Source: [Roblox](https://create.roblox.com/docs/studio/plugins)
- Author: Not individually identified
- Published: Not stated; living documentation
- Review mode: documentation body reviewed.
- Reviewed scope: Selection example and ChangeHistoryService recording lifecycle, including reload behavior.
- Used by: [Undoable authoring patches and stale selections](07%20Undoable%20authoring%20patches%20and%20stale%20selections.md).

## Animation events

- Source: [Roblox](https://create.roblox.com/docs/animation/events)
- Author: Not individually identified
- Published: Not stated; living documentation
- Review mode: documentation body reviewed.
- Reviewed scope: Named markers, repeated event names, string parameters, and marker signals.
- Used by: [Animation marker contracts after clip revision](08%20Animation%20marker%20contracts%20after%20clip%20revision.md).

## ContentProvider

- Source: [Roblox](https://create.roblox.com/docs/reference/engine/classes/ContentProvider)
- Author: Not individually identified
- Published: Not stated; living documentation
- Review mode: relevant official Markdown API description reviewed.
- Reviewed scope: PreloadAsync individual statuses, failures, unsupported targets, and texture residency qualification.
- Used by: [Per-participant asset readiness outcome ledgers](09%20Per-participant%20asset%20readiness%20outcome%20ledgers.md).

## WorldRoot

- Source: [Roblox](https://create.roblox.com/docs/reference/engine/classes/WorldRoot)
- Author: Not individually identified
- Published: Not stated; living documentation
- Review mode: relevant official Markdown API descriptions reviewed.
- Reviewed scope: Blockcast initial overlap, starting CFrame/direction inputs, bounding-box query semantics, BulkMoveTo constraints.
- Used by: [Server and client spatial query disagreement](10%20Server%20and%20client%20spatial%20query%20disagreement.md) · [Projectile sweeps at initial overlap and rotation](11%20Projectile%20sweeps%20at%20initial%20overlap%20and%20rotation.md).

## Instance streaming

- Source: [Roblox](https://create.roblox.com/docs/workspace/streaming)
- Author: Not individually identified
- Published: Not stated; living documentation
- Review mode: documentation body reviewed in first pass; context reused.
- Reviewed scope: Stream-in/out semantics, partial client scene, model modes, and debugging. No streaming configuration changes.
- Used by: [Server and client spatial query disagreement](10%20Server%20and%20client%20spatial%20query%20disagreement.md).

## BasePart GetVelocityAtPosition

- Source: [Roblox](https://create.roblox.com/docs/reference/engine/classes/BasePart)
- Author: Not individually identified
- Published: Not stated; living documentation
- Review mode: relevant official Markdown API description reviewed.
- Reviewed scope: World-space point velocity and rotating assembly point differences.
- Used by: [Release from rotating supports and gravity](12%20Release%20from%20rotating%20supports%20and%20gravity.md).

## Network usage profiling

- Source: [Roblox](https://create.roblox.com/docs/performance-optimization/microprofiler/network)
- Author: Not individually identified
- Published: Not stated; living documentation
- Review mode: documentation body reviewed.
- Reviewed scope: Frame dumps, packet categories, asset request views, and Low/High observation cost.
- Used by: [Bounded diagnostics without cardinality explosions](13%20Bounded%20diagnostics%20without%20cardinality%20explosions.md) · [Profiling experiments with observer effects](15%20Profiling%20experiments%20with%20observer%20effects.md).

## Parallel Luau

- Source: [Roblox](https://create.roblox.com/docs/scripting/multithreading)
- Author: Not individually identified
- Published: Not stated; living documentation
- Review mode: documentation body and relevant example reviewed.
- Reviewed scope: Actor execution, synchronization, safety tags, require boundaries, messaging, and serial result checking.
- Used by: [Parallel workers and stale result rejection](14%20Parallel%20workers%20and%20stale%20result%20rejection.md).

## How we make Luau fast

- Source: [Luau](https://luau.org/performance/)
- Author: Not individually identified
- Published: Not stated; living documentation
- Review mode: article body reviewed.
- Reviewed scope: Interpreter/compiler optimizations, idiomatic operations, temporary allocations, and garbage collection.
- Used by: [Profiling experiments with observer effects](15%20Profiling%20experiments%20with%20observer%20effects.md).

## VALORANT's 128-Tick Servers

- Source: [Riot Games](https://www.riotgames.com/en/news/valorants-128-tick-servers)
- Author: Brent Randall
- Published: 2020-08-31
- Review mode: relevant article sections reviewed in first pass; context reused.
- Reviewed scope: Subsystem budgets, instrumentation, workload changes, and production environment.
- Used by: [Profiling experiments with observer effects](15%20Profiling%20experiments%20with%20observer%20effects.md).

## Experience configs

- Source: [Roblox](https://create.roblox.com/docs/production/configs)
- Author: Not individually identified
- Published: Not stated; living documentation
- Review mode: documentation body reviewed.
- Reviewed scope: Staging, fixed snapshots, refresh, missing keys, connection failure behavior, and restoring staged versions.
- Used by: [Reverting a release across dependent versions](16%20Reverting%20a%20release%20across%20dependent%20versions.md).

## Determinism in League of Legends: Implementation

- Source: [Riot Games](https://www.riotgames.com/en/news/determinism-league-legends-implementation)
- Author: Not individually identified
- Published: 2017-06-20
- Review mode: relevant article sections reviewed in first pass; context reused.
- Reviewed scope: Gameplay determinism, time, ordering, asynchronous processing, recorded inputs, and limitations.
- Used by: [Metamorphic ability tests and counterexamples](17%20Metamorphic%20ability%20tests%20and%20counterexamples.md).

Related: [Study index](INDEX.md).
