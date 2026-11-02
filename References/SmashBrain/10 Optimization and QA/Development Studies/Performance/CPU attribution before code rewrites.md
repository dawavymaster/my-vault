---
title: "CPU attribution before code rewrites"
tags: [development, performance]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# CPU attribution before code rewrites

Related: [Discipline index](INDEX.md) · [Frame pacing and tail latency](Frame%20pacing%20and%20tail%20latency.md) · [Event frequency and work scheduling](Event%20frequency%20and%20work%20scheduling.md) · [Code map](../../../08%20Scripting%20and%20APIs/SMASH%20Production/Code%20map.md)

An expensive frame does not identify which script deserves rewriting. Begin with a reproducible symptom and a trace, then separate recurring work from rare bursts. Inspect whether cost scales with players, effects, targets or elapsed session time. This tells the investigator what to vary in the next experiment and prevents optimizing whichever script happens to look complicated.

Roblox's Script Profiler measures CPU-consuming calls; waiting threads are not represented as CPU work. [Script Profiler](https://create.roblox.com/docs/studio/optimization/scriptprofiler) A low cost in that view therefore does not establish that a user-facing operation completes promptly. Combine its attribution with event timestamps when studying a delayed action. Preserve the capture and candidate revision so a later comparison is not based on memory.

For a suspected target scan, vary the number of eligible actors while holding the rendered scene as stable as possible. For a suspected UI update, vary the number of changed values rather than just opening and closing the panel. If the measured relationship matches the hypothesis, make a narrowly scoped experiment and repeat it. Verify result correctness alongside speed: a scan that becomes cheap because it silently ignores valid targets is not an optimization. Do not replace approved locomotion or introduce broad architecture changes merely because a profiler exposes one costly call site.

*Evidence: official documentation consulted 2026-10-15; production decisions and validation exercises here are proposed SMASH guidance, not executed tests.*
