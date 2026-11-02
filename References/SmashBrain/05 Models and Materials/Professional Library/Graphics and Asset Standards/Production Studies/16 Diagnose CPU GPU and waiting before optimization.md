---
title: "16 Diagnose CPU GPU and waiting before optimization"
tags: ["smash", "graphics-production", "claude-execution"]
date: 2026-10-24
type: original-production-study
---

# 16 Diagnose CPU GPU and waiting before optimization

**Evidence status:** Original production synthesis. Linked primary passages inform the distinction being discussed; proposed tests were not executed. No live game, model, animation, profiler or audio changes are claimed.

Primary references: [glGetQueryObject](../OpenGL/glGetQueryObject.md), [glFenceSync](../OpenGL/glFenceSync.md), [vkWaitForFences](../Vulkan/vkWaitForFences.md).

Native rendering references distinguish work submission, query results and synchronization. Their value for Roblox production is conceptual: elapsed frame time can include different kinds of work and waiting. These functions are not available as ordinary Luau profiling tools. Use the platform's supported profiler and current project instrumentation.

Write a bottleneck hypothesis before changing code. Examples include too much per-frame script work, excessive visible rendering cost, expensive physics interactions, repeated allocation or waiting on a resource. State what evidence would support or weaken the hypothesis. A vague instruction to optimize everything produces changes that are difficult to evaluate and easy to misattribute.

Create a repeatable workload and record a baseline. Fix the scene, action count, camera path, device and quality settings. Separate cold-start behavior from warmed-up repetition where relevant. One unusually smooth run is not enough; compare representative runs and note variability. Avoid treating average frame rate as the only outcome when intermittent stalls dominate player experience.

Change one meaningful factor at a time. Reducing visual screen coverage, actor count or script frequency can help isolate a class of cost. Each comparison is a clue, not a universal proof. A resolution change can affect several rendering stages, and a lower actor count can change rendering, scripts and physics simultaneously. Use profiler evidence to narrow the interpretation.

For a cinematic, examine transitions into and out of the shot as well as steady playback. Asset loading, camera setup and cleanup can produce stalls even if the middle of the sequence is smooth. For an arena ability, inspect repeated activation and cancellation rather than only a single successful use.

Acceptance requires an evidence trail from hypothesis to measurement to localized change, followed by the same workload and a correctness check. Claude should report the metric improved, the tradeoff introduced and the untested conditions. It should not promise zero bugs or universal performance from an unmeasured code cleanup. This note proposes a process; no profiler capture was made.

Related: [13 Transparent layer cost and non-mesh VFX budgets](13%20Transparent%20layer%20cost%20and%20non-mesh%20VFX%20budgets.md), [14 Lighting and shadow budgets by visual responsibility](14%20Lighting%20and%20shadow%20budgets%20by%20visual%20responsibility.md), [15 Model texture memory and LOD as separate budgets](15%20Model%20texture%20memory%20and%20LOD%20as%20separate%20budgets.md), [Study index](INDEX.md).
