---
title: "Frame pacing and tail latency"
tags: [development, performance]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Frame pacing and tail latency

Related: [Discipline index](INDEX.md) · [CPU attribution before code rewrites](CPU%20attribution%20before%20code%20rewrites.md) · [Cold and warm load comparisons](Cold%20and%20warm%20load%20comparisons.md) · [Performance budgets from repeatable scenes](../../../14%20Studio%20Production/Knowledge/Concepts/Performance%20budgets%20from%20repeatable%20scenes.md)

Average frame rate can conceal the moment that matters most: a sudden pause as a threat begins. Define a measurement window that includes idle play, approach, simultaneous abilities and recovery. Inspect the distribution of frame durations and the slowest meaningful bursts, not only the average shown after the fight has ended.

Roblox's MicroProfiler walkthrough uses the frame timeline to locate expensive work. [Use the MicroProfiler](https://create.roblox.com/docs/performance-optimization/microprofiler/use-microprofiler) The proposed SMASH review pairs that trace with a repeatable action sequence and a video timestamp. Record the device, graphics setting, camera direction, player count and whether the assets were already loaded. A useful comparison changes one suspected cost while keeping these conditions stable.

If a candidate optimization lowers average cost but introduces a large periodic cleanup pause, it may worsen combat readability. Likewise, a warm desktop capture cannot establish first-use behavior on mobile. Record both the frequency and duration of interruptions, and note whether they coincide with input, contact or camera return. Distinguish an engine scheduling observation from a proven cause; a nearby label in a trace is a hypothesis until removing or isolating that work changes the result. The acceptance decision should prioritize predictable action timing within the supported device envelope rather than an impressive peak FPS number.

*Evidence: official documentation consulted 2026-10-15; production decisions and validation exercises here are proposed SMASH guidance, not executed tests.*
