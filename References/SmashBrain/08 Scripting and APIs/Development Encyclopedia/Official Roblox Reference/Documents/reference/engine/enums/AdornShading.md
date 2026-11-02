---
title: AdornShading — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/AdornShading.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AdornShading.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# AdornShading

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AdornShading.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Determines the shading material and render pass used to draw a handle
adornment.


Used by the `Shading` property on handle adornments
([BoxHandleAdornment](../classes/BoxHandleAdornment.md), [SphereHandleAdornment](../classes/SphereHandleAdornment.md),
[CylinderHandleAdornment](../classes/CylinderHandleAdornment.md), [ConeHandleAdornment](../classes/ConeHandleAdornment.md),
[PyramidHandleAdornment](https://create.roblox.com/docs/reference/engine/classes/PyramidHandleAdornment.md%29) to control whether the adornment is drawn
unlit or lit by the scene, and whether it renders through occluding geometry
or on top of everything.


## Items

### Default

Draws the adornment unlit and occluded by scene geometry like an ordinary
world object.


**Value:** 0

### Shaded

Draws the adornment lit by scene lighting and occluded by scene geometry.


**Value:** 1

### XRay

Draws the adornment unlit and visible through geometry that would
otherwise occlude it.


**Value:** 2

### XRayShaded

Draws the adornment lit by scene lighting and visible through geometry
that would otherwise occlude it.


**Value:** 3

### AlwaysOnTop

Draws the adornment unlit on top of all other geometry with no depth
testing.


**Value:** 4

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
