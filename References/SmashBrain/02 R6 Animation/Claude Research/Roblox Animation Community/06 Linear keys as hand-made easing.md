---
title: "Linear keys as hand-made easing"
tags: [research, animation, roblox, easing, spacing, track-h, claude-campaign]
date: 2026-10-25
---

# Linear keys as hand-made easing

**Purpose:** settle a recurring community argument ("never use linear" versus "linear gives the most control") and say when each wins on R6.

## Mechanism (own words)

Beginners' first clips are often all Linear, and critics respond "too much linear, add easing" (DevForum 1322282, 1502126). Experienced animators push back:
- Jespone (225752): linear keys are "more powerful than you think". When no easing style fits, place extra keys yourself so the motion speeds up and slows down where you want. Only do it after mastering easing styles, because styles save time.
- DoggoAnim (1502126): prefers linear because it gives the most control; any easing effect can be built with extra linear keys.
- The Moon guide (476330): avoid too much linear, but "spam" linear keys at 3-10 frame intervals for arcs, fake physics and ragdolls, so it looks as if a graph editor was used.

Both camps are describing **spacing**. An easing style is a formula for spacing between two keys. A cluster of linear keys is a hand-drawn version of the same thing, with three advantages:
1. The path can bend (an arc), which one eased segment between two poses cannot do.
2. Each joint can have its own spacing.
3. The baked result is engine-neutral: it avoids the [Cubic flip](02%20Cubic%20versus%20CubicV2%20and%20the%20editor-runtime%20flip.md) and the [direction ambiguity](01%20PoseEasingDirection%20is%20not%20TweenService%20direction.md).

## Exact spacing for a hand-made ease-in (90° over 6 frames)

Quadratic ease-in values at frames 0-6: 0°, 2.5°, 10°, 22.5°, 40°, 62.5°, 90°. Key those seven values with Linear and the result matches a Quad ease-in, sampled at the authoring rate. A per-frame step of 27.5° at the end gives a strong snap into contact while staying under Track A's 45° limb-step limit.

## Application to Smash Universe

- Eclipse has a graph editor, so its curves are the first choice for spacing. Hand-made linear clusters are the fallback for arcs: whole-arm swings, spins, and paths that must curve around the body.
- Roblox's official runtime notes say dense, uniformly sampled linear keyframes are stored compactly as quaternions (2021 staff announcement). Baked linear data is therefore efficient, not a performance worry.
- Don't mix approaches inside one segment. Pick either a styled pair of keys or a linear cluster.

## Failure checklist

- [ ] All-linear clip with two keys per move (robotic, the most common beginner fault).
- [ ] Linear cluster with even steps (it is still linear motion).
- [ ] Arc made from one eased segment, so the hand cuts through the body.
- [ ] Per-frame step over 45° on a limb without a trail to carry it.

## Sources and what was read

- DevForum (lead): Jespone's guide, https://devforum.roblox.com/t/225752. Read ("More linear" tip).
- DevForum (lead): "New animator here, looking for help", https://devforum.roblox.com/t/1502126. Read.
- DevForum (lead): "My first actual Moon Animator animation", https://devforum.roblox.com/t/1322282. Read.
- DevForum (lead): Moon 2 unofficial guide, https://devforum.roblox.com/t/476330. Read (tips 1-2).
- DevForum Roblox staff announcement: "Animation Engine - Runtime Changes and Fixes", https://devforum.roblox.com/t/1320674. Read (quaternion storage for dense linear keys).

## Evidence limits

The equivalence is mathematical. Visual results were not compared in Studio.

## Next exercise

Build the same 90° strike twice, as a 2-key CubicV2 pair and as a 7-key linear cluster, and compare sampled angles at runtime.

Related: [Track H index](INDEX.md) · [Spacing grids](05%20Keyframe%20spacing%20grids%20and%20pose%20clusters.md) · [Robotic, linear, stiff](C3%20Critique%20pattern%20-%20robotic%20linear%20stiff.md) · [Authoring FPS](11%20Authoring%20FPS%2030%20versus%2060%20and%20key%20density.md)
