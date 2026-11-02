---
title: "Scene Analysis - resource ownership and repeated-use growth"
tags: [research, roblox, engineering, tools, integration, candidate]
date: 2026-10-24
evidence_status: primary-source-reviewed-proposed-pilot
implementation_tested: false
---

# Scene Analysis - resource ownership and repeated-use growth

**Type:** Built-in Studio resource inspector with engine API. **Disposition:** High-value existing tool; use repeated lifecycle measurements.

## Source-backed capability
Scene Analysis provides views for script heap, unparented instances, instance composition, audio, animation and rendered geometry. Roblox documents SceneAnalysisService access through MCP. Its own guidance distinguishes retained references from proven leaks and warns that Studio resource statistics can differ from player devices.

## Original SMASH fit assessment
This is particularly useful for a hero swap or cutscene that looks correct once but gets heavier after repeated use. Separate three questions: which resource category grows, which owner keeps it alive, and whether growth stops at a deliberate bounded cache. An unparented effect container may be a valid pool. It becomes a problem when each activation leaves a new retained copy and the pool has no bound.

Capture the same lifecycle boundary each time: initial idle, after a fixed number of ability uses, after cleanup, and after another identical batch. Record server and client separately. An animation-memory increase should be tied to the expected hero set and owner lifetimes; it is not an instruction to erase approved animation assets or stop all tracks globally.

## Exact proposed pilot
In a disposable test place, activate one ability twenty times, with complete cleanup between runs, then repeat the batch. Record the relevant script/asset/instance categories at each boundary. Compare against an equally long idle session. If a suspicious owner is found, inspect only its references, connections, scheduled work and pools. Propose a bounded lifetime fix and repeat the two batches with unchanged visuals.

## Failure and acceptance
Reject conclusions based solely on a single snapshot, forced garbage collection or a world with the important assets unloaded. Accept a bounded cache only when its capacity and release policy are intentional, its retained resources are useful, and later batches stop increasing without losing effects. Preserve counts and owners, not just screenshots of a smaller treemap. If the installed MCP/API does not expose the documented service, use the supported visual tool and record that limitation.

## Claude task prompt
“Find the owning lifecycle of the growth. Distinguish a bounded cache from accumulating abandoned objects, and verify the same visible ability after the proposed cleanup.”

## Source, maintenance and cost receipt

- [Roblox primary documentation](https://create.roblox.com/docs/performance-optimization/scene-analysis); checked 2026-10-24. Creator-docs path history 142fcd904f85402757066a1f15ff474e9880d3bb, 2026-07-13; live page checked 2026-10-24.
- [Roblox primary documentation](https://create.roblox.com/docs/reference/engine/classes/SceneAnalysisService); checked 2026-10-24. Living API reference checked 2026-10-24.

Built into Studio/client, not a separate plugin purchase. Studio/account eligibility and installed-version availability still apply.

Apart from explicitly labeled coordinator inventory, evidence is document/repository review, not installed-version verification, package execution, live-game testing or proof that a running Claude session loaded these notes. Source metadata is dated; verify it again before adoption.

Related: [MicroProfiler - frame spikes before optimization](02%20MicroProfiler%20-%20frame%20spikes%20before%20optimization.md) · [Script Profiler - CPU attribution without confusing waiting](04%20Script%20Profiler%20-%20CPU%20attribution%20without%20confusing%20waiting.md) · [Lune - offline authoring automation with honest engine limits](10%20Lune%20-%20offline%20authoring%20automation%20with%20honest%20engine%20limits.md) · [Repeated ability lifecycle - separate useful caches from leaks](../Workflows/W03%20Repeated%20ability%20lifecycle%20-%20separate%20useful%20caches%20from%20leaks.md) · [Research index](../INDEX.md)
