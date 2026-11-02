---
title: "Sparks follow birth and age instead of frame counters"
date: 2026-10-16
tags: [vfx, non-mesh, offline-experiment, evidence]
status: offline-tested-runtime-untested
---

# Sparks follow birth and age instead of frame counters

The motion problem in this experiment is small but important: fourteen sparks must follow stable trajectories even when frames are requested out of order. A renderer that advances positions once per requested image would accidentally couple appearance to the sampling schedule. Here each spark has an identity, a birth time, a lifetime, an initial radial distance, a speed and a deceleration. Its position is evaluated from absolute effect time. Requesting a late frame first therefore produces the same coordinates as requesting every earlier frame first; no hidden simulation state needs to be replayed.

The identities run from spark-00 through spark-13. A SHA-256 digest of seed, identity and parameter channel supplies deterministic variation. The channels separately select angle, birth, lifetime, speed, origin radius and width. This avoids allocating random numbers according to list position. The executed insertion test prepends an unrelated identity and reverses the list, then compares the existing named spark states. Those trajectories remain identical. This is a guarantee about parameter assignment and numeric state, not a promise that arbitrary reordered translucent layers always produce identical composite colors.

Births occupy 0.08 to 0.23 seconds, lifetimes 0.40 to 0.70 seconds, and initial speeds 60 to 105 authored pixels per second. An active spark's head distance follows origin plus speed times age minus half the deceleration times age squared. Deceleration is forty pixels per second squared. The tail is placed behind the head using current speed and a 0.07-second length scale, clamped against the origin. The visible shape is a soft capsule between these points. It approximates a streak; it does not integrate an actual trail history or simulate an accelerating particle cloud.

Emission and cleanup are separate decisions. No spark exists before its individual birth, and its own lifetime ends its contribution. A global effect gate additionally removes all output at one second. The initial envelope rises over 0.035 seconds for each spark, preventing every birth from appearing at full alpha. The tests probe just before each birth and just after each lifetime, as well as negative effect time, zero, exact cleanup and later times. The saved sequence records the active identities per frame, allowing an unexpected surviving mark to be traced to its owner instead of judged only by eye.

The common-time check compares analytic coordinates at sixteen shared timestamps representable by both twenty-four and sixty samples per second. Maximum coordinate difference is zero. This result confirms the time-based evaluator under those calls; it does not measure an engine scheduler, interpolation between texture cells or dropped-frame behavior. A separate Python process also regenerated both variants without changing original files. Cross-platform floating-point and image-library consistency remain outside this run. In a future Roblox test, these identities would remain authoring metadata unless an explicit implementation consumed them; they do not automatically seed native emitter randomness. The project should preserve that boundary instead of treating offline determinism as multiplayer synchronization.

Evidence: [Motion source](Artifacts/pulse_lab.py) · [Numeric results](Artifacts/validation-v1.json) · [Fresh-process results](Artifacts/repeatability-results.json)

Related: [Sixteen atlas cells and the duration they actually encode](Sixteen%20atlas%20cells%20and%20the%20duration%20they%20actually%20encode.md) · [Alpha and gutter checks that reject bad exports](Alpha%20and%20gutter%20checks%20that%20reject%20bad%20exports.md) · [Existing production context](../VFX%20and%20AI/Stable%20point%20identity%20for%20deterministic%20variation.md)
