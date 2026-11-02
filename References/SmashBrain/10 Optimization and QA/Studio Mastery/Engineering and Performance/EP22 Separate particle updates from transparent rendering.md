---
title: "Separate particle updates from transparent rendering"
date: 2026-10-25
tags: [smashbrain, engineering, nonmesh-vfx, profiling, rendering]
review_state: primary-source-reading-and-original-synthesis
runtime_tested: false
---

# Separate particle updates from transparent rendering

## Narrow evidence and failure case

An effect becomes expensive when it fills the camera, so Claude reduces every emitter's update rate. That may target the wrong work. Roblox's tag table identifies particle position/bounds work separately from waiting for the previous GPU frame. The improvement guide also calls out overlapping partial transparency and expensive ParticleEmitter property changes. Sources: [MicroProfiler tag table](https://create.roblox.com/docs/performance-optimization/microprofiler/tag-table), [Improve performance](https://create.roblox.com/docs/performance-optimization/improve), selected source bodies read 2026-10-25. These anchors establish categories to investigate, not a cost formula.

## Original attribution procedure

Start with a timeline and a hypothesis. “Too many particles” combines simulation/update work, submission, pixel coverage, texture preparation and repeated property writes into one vague accusation. State which stage appears to dominate and what change should affect it. Keep the directed action and camera constant while testing that hypothesis.

Design two different perturbations. For a coverage hypothesis, compare the same effect from a controlled farther view or remove one broad overlapping decorative layer in a disposable copy. For a property-update hypothesis, hold a redundant property at its already-correct value instead of assigning it repeatedly. A faster frame after either experiment is evidence about that comparison, not proof that all particle systems should use that remedy.

Do not add together nested profiler label durations as if they were independent costs. A parent label can contain its children, and work on different threads can overlap. Read the hierarchy and timing relationship. Likewise, a long waiting label may reflect work queued earlier, not expensive instructions inside the waiting function. Record enough adjacent frames to see what preceded the stall.

Low GPU activity is not by itself proof of a scripting bottleneck. Intel's [GPU/CPU scenario cookbook](https://www.intel.com/content/www/us/en/docs/gpa/cookbook/2023-3/identify-basic-gpu-cpu-bound-scenarios.html), dated 2023-09-28 and body read 2026-10-25, separately describes VSync-limited queues and interference from other GPU processes. The original implication for this investigation is to record caps, display conditions and competing workload before attributing every wait to the effect. This is conceptual evidence; no Intel tool was installed or executed.

## Preserve spatial design during the experiment

The earlier screen-coverage study explains role sheets and useful viewpoints. Here the distinct objective is causal isolation. A density cut that changes origin, depth, duration and silhouette simultaneously prevents a useful conclusion. Prefer one candidate that removes redundant overlap while retaining the front, middle and rear cues that make the effect spatially legible.

The official environmental-art tutorial describes reviewing overlapping transparent layers across large screen areas. Source: [Optimize your game](https://create.roblox.com/docs/tutorials/curriculums/environmental-art/optimize-your-experience), transparency section read 2026-10-25. Its environmental example motivates an analogous VFX experiment; it does not establish how any specific Forge effect is rendered.

Use a close camera, ordinary combat camera and oblique camera as distinct cases. An effect that is affordable at gameplay distance can become a large transparent stack during its own cutscene. Keep the nonmesh requirement: replacing the effect with mesh sheets is a change of construction, not a neutral performance optimization. Green Lantern constructs and physical props retain their separate approved categories.

## Concrete interpretation matrix

If coverage changes substantially but update labels remain similar and overall frame time improves, investigate render work next. If redundant property writes disappear and the relevant CPU interval shrinks while the image is unchanged, inspect the update path. If the first activation is slow but repeats are smooth, investigate preparation and readiness separately. These are diagnostic directions, not automatic verdicts; actual captures can contain several bottlenecks at once.

Roblox Stats exposes distinct CPU-render and GPU-render timing properties. Source: [Stats](https://create.roblox.com/docs/reference/engine/classes/Stats), selected API descriptions read 2026-10-25. A collector must establish its units and availability before combining such values with frame intervals. The offline tool in this lane accepts declared milliseconds and never relabels a scheduler interval as GPU execution time.

## Acceptance and prompt

Acceptance requires a narrower causal explanation, an observed cost improvement under matched conditions, and preserved spatial/temporal roles. A visually flattened result fails even if its graph improves. No profiler capture or renderer measurement was performed in this session; this is an original experiment design based on primary descriptions.

“Identify the expensive stage before changing the effect. Separate coverage, property writes, particle updates and readiness. Preserve spatial layers and compare one controlled change at a time. Explain what the capture supports, including nested labels and waits, instead of announcing that particle count was the problem.”

Related: [Screen coverage](EP07%20Nonmesh%20effects%20and%20screen%20coverage%20budgets.md), [Honest frame summaries](EP21%20Frame%20statistics%20that%20cannot%20hide%20the%20contact%20hitch.md), [Per-activation readiness](EP24%20Late%20assets%20must%20not%20replay%20missed%20impacts.md), [Index](INDEX.md)
