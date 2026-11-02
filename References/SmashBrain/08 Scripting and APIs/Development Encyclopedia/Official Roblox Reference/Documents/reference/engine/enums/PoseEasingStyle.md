---
title: PoseEasingStyle — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/PoseEasingStyle.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/PoseEasingStyle.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# PoseEasingStyle

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/PoseEasingStyle.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Specifies the interpolation curve used when blending between keyframe
[Poses](../classes/Pose.md) in a [KeyframeSequence](../classes/KeyframeSequence.md).


Controls how a [Pose](../classes/Pose.md) transitions from one keyframe to the next in a
[KeyframeSequence](../classes/KeyframeSequence.md). The value is set via the [Pose.EasingStyle](../classes/Pose.md)
property, which defaults to [PoseEasingStyle.Linear](PoseEasingStyle.md). For asymmetric
styles such as [PoseEasingStyle.Elastic](PoseEasingStyle.md), [PoseEasingStyle.Bounce](PoseEasingStyle.md),
and [PoseEasingStyle.CubicV2](PoseEasingStyle.md), the direction of the curve is further
controlled by [PoseEasingDirection](PoseEasingDirection.md). [PoseEasingStyle.Cubic](PoseEasingStyle.md) is a
legacy alias with a known direction-reversal bug between the Animation Editor
and runtime; use [PoseEasingStyle.CubicV2](PoseEasingStyle.md) for all new work.


## Items

### Linear

Poses interpolate linearly between keyframes.


**Value:** 0

### Constant

Poses do not interpolate but snap to the keyframe indicated by the
[PoseEasingDirection](PoseEasingDirection.md).


**Value:** 1

### Elastic

Pose interpolation overshoots like an elastic curve.


**Value:** 2

### Cubic

Deprecated - Use [PoseEasingStyle.CubicV2](PoseEasingStyle.md). Pose interpolation is a
cubic curve between keyframes based on the [PoseEasingDirection](PoseEasingDirection.md).


**Value:** 3

**Deprecation Message:** Use CubicV2 going forward, Cubic has a bug where the direction is reversed
between the editor and runtime.


### Bounce

Pose interpolation produces a bounce-like effect between keyframes.


**Value:** 4

### CubicV2

Pose interpolation is a cubic curve between keyframes based on
[PoseEasingDirection](PoseEasingDirection.md).


**Value:** 5

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
