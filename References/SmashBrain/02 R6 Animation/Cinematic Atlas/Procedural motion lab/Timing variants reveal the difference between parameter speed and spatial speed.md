---
title: "Timing variants reveal the difference between parameter speed and spatial speed"
tags: [research, vfx, procedural-motion, offline-experiment]
date: 2026-10-16
status: executed-offline-study
implementation: false
offline_executed: true
---

# Timing variants reveal the difference between parameter speed and spatial speed

The [4.4 Curve API](https://docs.blender.org/api/4.4/bpy.types.Curve.html) documents curve data and bevel controls. The progression functions and speed measurements below are this experiment’s original construction and measured results.

The three rendered variants change only the function that advances a tip along the same seeded guide. This is a useful controlled experiment because a reviewer can attribute the large differences in position to timing rather than to a new camera, texture or random arrangement. The linear variant uses normalized time directly. The ease-in-out variant applies a cubic smoothstep. The snap-release variant divides progression into a restrained opening, a concentrated middle advance and a slow final approach. These are authored motion hypotheses, not approved ability timings.

The matched contact sheet makes the difference visible. At 0.25 seconds the linear tip has progressed to 0.20 of its path parameter, while ease-in-out reaches about 0.104 and snap-release about 0.074. At 0.75 seconds linear is at 0.60, ease-in-out at 0.648 and snap-release near 0.903. The bottom row therefore spends longer near the left source before appearing much farther toward the right target. That observation comes from the rendered sheet and corresponding numeric measurements. It is not a claim that the snap variant feels better in gameplay or has been reviewed in continuous combat footage.

The experiment also exposes an easy labeling mistake: linear parameter progression is not constant spatial speed. The centerline rises and falls along a curved path, so equal changes in its parameter cover different distances. A numeric probe sampled the primary tip at 240 intervals per second. The linear variant's measured speed ranged from approximately 3.255 to 5.096 study units per second. Ease-in-out ranged from roughly 0.051 to 5.471, while snap-release reached approximately 13.149 at its fastest sampled interval. These values describe finite differences of the constructed tip, not exact analytical extrema or perceived screen speed.

That distinction changes the next authoring decision. If the intended effect must travel at constant distance per second, the builder needs an arc-length mapping or another distance-based parameterization. If the intended result is a deliberately accelerated strike, the current nonuniform speed may be useful, but it must be chosen consciously. Increasing the number of render frames will reveal the motion more clearly; it will not change the underlying speed law. Likewise, calling a curve smooth does not guarantee a clear release beat.

The sixteen PNG samples are 1/12 second apart. The optional GIF previews use 80-millisecond frames because that format quantizes timing; they are convenience previews, not exact playback evidence. For precise comparison, use the timestamped contact sheets or regenerate a higher-rate sequence from the numeric specification. The next review should isolate the question of perceived anticipation and release while holding width and brightness constant. A later study could alter those variables deliberately, but combining them now would make this first timing result harder to interpret.

Evidence: [Matched timing sheet](Artifacts/timing-comparison.png) · [Numeric speed measurements](Artifacts/timing-measurements.json) · [Timing and geometry source](Artifacts/motion_spec.py)

![Controlled comparison](Artifacts/timing-comparison.png)

Related: [Lab index](INDEX.md) · [An isolated Blender experiment that produces inspectable evidence](An%20isolated%20Blender%20experiment%20that%20produces%20inspectable%20evidence.md) · [Clean endings can pass while contact storytelling remains incomplete](Clean%20endings%20can%20pass%20while%20contact%20storytelling%20remains%20incomplete.md) · [A geometry-only correction opens dark gaps between energy strands](A%20geometry-only%20correction%20opens%20dark%20gaps%20between%20energy%20strands.md) · [Earlier design study: Parameter search with fixed cameras and controlled variants](../../../03%20VFX/Cinematic%20Atlas/VFX%20and%20AI/Parameter%20search%20with%20fixed%20cameras%20and%20controlled%20variants.md)
