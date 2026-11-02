---
title: GradientType — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/GradientType.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/GradientType.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# GradientType

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/GradientType.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Used alongside [UIGradient.Type](../classes/UIGradient.md) to set the shape of the gradient.


Used alongside [UIGradient.Type](../classes/UIGradient.md) to set the shape of the gradient as
linear, radial, elliptical, or conical.


## Items

### Linear

The color/transparency sequence transitions in a straight line across the
element. The direction is controlled by
[Rotation](../classes/UIGradient.md) and the position by
[Offset](../classes/UIGradient.md).


**Value:** 0

### Radial

The color/transparency sequence radiates outward from the element's
center, optionally shifted by [Offset](../classes/UIGradient.md). The radius
is defined by the average of the element's width and height divided by
two, effectively `(width+height)/4`. [Rotation](../classes/UIGradient.md)
has no effect on a radial gradient.


**Value:** 1

### Conical

The color/transparency sequence sweeps clockwise around the center of the
element, optionally shifted by [Offset](../classes/UIGradient.md).
[Rotation](../classes/UIGradient.md) controls the starting angle of the
sweep.


**Value:** 2

### Elliptical

The color/transparency sequence radiates outward from the element's center
in an ellipse, optionally shifted by [Offset](../classes/UIGradient.md). The
ellipse's horizontal and vertical radii are half the element's width and
height, respectively, so the ellipse fits the element's bounds.
[Rotation](../classes/UIGradient.md) rotates the ellipse's axes.


**Value:** 3

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
