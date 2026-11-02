---
title: PartType — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/PartType.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/PartType.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# PartType

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/PartType.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Controls the [Part.Shape](../classes/Part.md) of an object.


The **PartType** enum specifies the primitive geometry shape of a
[Part](../classes/Part.md), assigned through its [Shape](../classes/Part.md) property. A new
[Part](../classes/Part.md) defaults to `Block`. The five available shapes are Ball (sphere),
Block (rectangular prism), Cylinder (oriented along the X axis), Wedge (a ramp
with a slope on one face), and CornerWedge (a ramp with slopes on two
perpendicular faces).


## Items

### Ball

A spherical shape.


**Value:** 0

### Block

A block shape.


**Value:** 1

### Cylinder

A cylinder shape oriented along the **X** axis.


**Value:** 2

### Wedge

A wedge shape with a slope on one side.


**Value:** 3

### CornerWedge

A wedge shape with slopes on two sides.


**Value:** 4

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
