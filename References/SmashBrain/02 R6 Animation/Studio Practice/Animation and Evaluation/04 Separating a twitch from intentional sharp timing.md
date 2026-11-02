---
title: "Separating a twitch from intentional sharp timing"
tags: [studio-practice, animation, blender, evaluation]
date: 2026-10-24
status: applied-research-and-bounded-tests
---

# Separating a twitch from intentional sharp timing

Related: [Track index](INDEX.md) · [Clock domains](../../../10%20Optimization%20and%20QA/Studio%20Practice/Engineering%20and%20Reliability/01%20Clock%20domains%20and%20contact%20evidence.md) · [Transition ownership](../Animation%20Studio%20Methods/01%20Transition%20ownership%20before%20curve%20polishing.md)

Sharp animation is not the same as unstable animation. A fast punch, a held anticipation and an abrupt impact accent can be intentional. A duplicated track, reset parent transform or incorrect blend can produce an equally abrupt pose change without intention. The useful question is which discontinuity belongs to the performance and which belongs to the system. An indiscriminate smoothing pass can damage both.

## A narrow measurable signal

The Blender evaluator computes the shortest quaternion rotation between sampled orientations and divides by elapsed seconds using scene FPS and fps_base. It does not compare Euler values directly. Equivalent quaternion signs represent the same orientation; Euler wrap can look numerically dramatic without a large physical turn. The output lists above-threshold intervals for inspection rather than automatically calling the animation bad.

In the isolated fixture, a smooth ninety-degree turn over twenty-three frame intervals at 24 FPS peaks near 93.9 degrees per second and stays below the chosen test threshold. A one-frame rotation excursion peaks near 3300.2 degrees per second and requests review. The latter is a deliberately injected fault. Neither number is a universal artistic limit. A stylized slash or spinning prop may legitimately be faster than the former, and a very small repeated oscillation can be objectionable without a large peak.

Sampling also has limits. The shortest interval cannot reconstruct more than a half-turn between samples. Dense sampling, visible trajectories and authored intent are needed for rapid spins. Do not claim an absence of jitter from sparse stills or a broad average. Look at the exact interval, its neighboring poses, the root trajectory and the relevant parent/constraint chain.

## Competing hypotheses

If the fault exists in the Blender source, inspect the action owner, rest pose, object transforms, constraints, NLA and interpolation. If it appears only in the export, compare the same local/world transform at known event times and inspect FPS, sampling, axes and rest-pose conversion. If it appears only in gameplay, inspect duplicate starts, priorities, event clocks, cancellation and the owner of world movement. Each branch suggests a different fix. Adding a corrective key in Blender will not necessarily remove an extra runtime track.

For an anime hold, ask whether the held pose remains intentional as the body or camera moves. The root may need to settle while the striking arm holds, or the torso may need a deliberate counteraction. A frozen intermediate pose with continued locomotion can look broken even when all joints technically interpolate correctly. The performance must be evaluated as a relationship between action phases rather than a list of isolated joint curves.

## Test an edit without losing the performance

Save an unchanged candidate and identify the first bad interval. Propose the smallest causal change: correct an incorrect parent space, remove a duplicate start, repair a transition, adjust a tangent or retime a specific phase. Keep the camera and playback conditions unchanged. Compare the surrounding phrase at normal speed after the change. Then review the impact, recovery and continuity into the next action. A correction that eliminates a measured spike but makes the action float is not automatically an improvement.

Ask Claude to record an expected observation for each diagnosis before executing a fix. For example, duplicate playback predicts a second start event near the hitch; a bad export axis predicts a consistent source/runtime orientation mismatch. This makes the investigation falsifiable. Return which hypothesis survived, what was changed and what remains uncertain. Do not convert the metric into a replacement for animator judgment.
