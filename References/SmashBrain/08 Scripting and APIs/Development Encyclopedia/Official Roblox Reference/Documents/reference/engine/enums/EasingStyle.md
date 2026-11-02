---
title: EasingStyle — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/EasingStyle.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/EasingStyle.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# EasingStyle

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/EasingStyle.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Enum used with [TweenInfo.new](../datatypes/TweenInfo.md) to control the motion of a
[Tween](../classes/Tween.md).


These enum values are passed to [TweenInfo.new()](../datatypes/TweenInfo.md) to
control the motion of a [Tween](../classes/Tween.md). The following graphs reflect easing
styles for [Enum.EasingDirection.In](EasingDirection.md). For graphs
reflecting [Enum.EasingDirection.Out](EasingDirection.md) and
[Enum.EasingDirection.InOut](EasingDirection.md), see
[UI&nbsp;Animations](../../../ui/animation.md#style).

[Upstream media: Graphs of EasingStyle variations with an ](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/enums/EasingStyle/Easing-Styles-In.png)


## Items

### Linear

Moves at a constant speed.


**Value:** 0

### Sine

Speed is determined by a sine wave for a gentle easing motion.


**Value:** 1

### Back

Slightly overshoots the target, then backs into place.


**Value:** 2

### Quad

Similar to `Sine` but with a slightly sharper curve based on quadratic
interpolation.


**Value:** 3

### Quart

Similar to `Cubic` but with an even sharper curve based on quartic
interpolation.


**Value:** 4

### Quint

Similar to `Quart` but with an even sharper curve based on quintic
interpolation.


**Value:** 5

### Bounce

Bounces backwards multiple times after reaching the target, before
eventually settling.


**Value:** 6

### Elastic

Moves as if attached to a rubber band, overshooting the target several
times.


**Value:** 7

### Exponential

The sharpest curve based on exponential interpolation.


**Value:** 8

### Circular

Follows a circular arc, such that acceleration is more sudden and
deceleration more gradual versus `Quint` or `Exponential`.


**Value:** 9

### Cubic

Similar to `Quad` but with a slightly sharper curve based on cubic
interpolation.


**Value:** 10

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
