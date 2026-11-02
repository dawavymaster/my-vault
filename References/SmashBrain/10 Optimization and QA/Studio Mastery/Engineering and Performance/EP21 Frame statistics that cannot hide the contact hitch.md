---
title: "Frame statistics that cannot hide the contact hitch"
date: 2026-10-25
tags: [smashbrain, engineering, frame-time, evidence, optimization]
review_state: primary-source-reading-and-offline-synthetic-tests
runtime_tested: false
---

# Frame statistics that cannot hide the contact hitch

## Narrow evidence and distinct question

The earlier frame-pacing study establishes why contact timing matters. This study specifies how a summary can conceal the very hitch it is supposed to detect. Roblox's official MicroProfiler walkthrough distinguishes recurring frame cost from occasional spikes and demonstrates narrowing a task through labels. Source: [MicroProfiler walkthrough](https://create.roblox.com/docs/performance-optimization/microprofiler/use-microprofiler), body read 2026-10-25. The statistics and fixtures below are original work, not Roblox benchmark results.

## Original measurement contract

Name the measured interval before calculating anything. A presented-frame interval, a scheduler callback interval, CPU rendering work and GPU rendering work are different quantities. Store capture method, units, viewport, device, quality, scenario, camera, workload and warmup policy. A file labeled “frame time” does not establish which of those it contains. The offline checker accepts declared frame intervals; it deliberately does not infer GPU cost from them.

The official [PresentMon console metric definitions](https://github.com/GameTechDev/PresentMon/blob/main/README-ConsoleApplication.md), selected table read 2026-10-25, distinguish CPU work/wait, GPU work/wait and displayed duration; a frame not displayed can have no displayed-duration value. This is a cross-tool warning about metric semantics, not a recommendation to install a collector or evidence that PresentMon was run here. Preserve metric version and missing-value meaning when adapting any external capture.

For durations in milliseconds, throughput is frame count divided by total elapsed seconds. Averaging each frame's reciprocal gives a different result and can overemphasize fast frames. With one 10 ms frame and one 100 ms frame, measured throughput is about 18.18 frames per second across 110 ms. The arithmetic average of the two instantaneous rates is 55. The checker tests that distinction with literal inputs.

Percentiles also need definitions. This tool uses nearest rank: sort the durations and select the element at the ceiling of percentile times count. With 99 frames of 10 ms and one frame of 100 ms, p99 is still 10 ms under that method. A report showing only p99 could hide the lone severe hitch. Always retain maximum, sample count, duration and the actual critical interval alongside distribution summaries.

## Contact-window evidence

Label the phase associated with each captured interval, and document how boundary-crossing intervals are assigned. A long interval spanning anticipation and impact should not disappear because the final sample timestamp falls into recovery. The tool retains a phase maximum, but phase labels are supplied evidence; it cannot discover the animation's actual contact from numbers alone.

Report both time spent in frames above budget and excess time beyond the budget. They answer different questions. Two frames of 20 and 30 ms with a 15 ms target occupy 50 ms of elapsed time; their excess is 20 ms. Neither quantity directly measures how long the player perceived an animation pause. Avoid renaming one metric as another to make a result sound better.

Comparisons require matching declared conditions. The checker rejects a different camera, viewport, workload or budget rather than silently treating it as a faster candidate. It reports different sample counts and capture durations without normalizing them away. That does not make every matched declaration a fair experiment: authentic capture provenance, comparable encounter schedules and repeated runs remain the researcher's responsibility.

Retain the raw capture and any filtering recipe. Renumbering rows after dropping slow or missing records can make a contiguous processed sequence look complete. The checker cannot recover omitted data from a polished JSON file. Its input hash identifies the bytes analyzed, so a preprocessing step also needs its own source identity and exclusion record before a real performance conclusion is justified.

## Concrete acceptance exercise

Capture one accepted move and one narrowly changed candidate in a later authorized environment. Preserve the same anticipation, attack count, contact, camera and aftermath. Inspect the largest intervals against visual playback. If the candidate improves the median but shifts setup into contact, reject it. If the maximum improves while the median changes slightly, inspect the tradeoff against the actual target device and quality requirement.

The original executable witness demonstrates biased FPS arithmetic and a p99 blind spot. Its tests also reject sequence gaps, duplicate sequence numbers, nonfinite durations and mismatched conditions. It cannot establish statistical significance, capture authenticity, animation quality or engine causation. Every output explicitly withholds a quality verdict.

## Claude task prompt

“State exactly what each duration measures and preserve capture conditions. Compute throughput from total time, disclose the percentile method, and inspect maximum plus contact-window evidence. Do not approve an optimization from average FPS or p99 alone. Keep the animation's directed timing and approved gameplay recovery unchanged.”

Related: [Earlier frame pacing](EP06%20Frame%20pacing%20across%20hitstop%20and%20effects.md), [Render-cost attribution](EP22%20Separate%20particle%20updates%20from%20transparent%20rendering.md), [Diagnostic guide](Tools/Presentation%20evidence%20guide.md), [Index](INDEX.md)
