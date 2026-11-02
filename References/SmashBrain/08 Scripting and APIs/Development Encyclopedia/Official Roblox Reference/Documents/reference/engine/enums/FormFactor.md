---
title: FormFactor — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/FormFactor.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/FormFactor.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# FormFactor

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/FormFactor.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Deprecated enum that previously controlled the minimum size and resize
increment of a [FormFactorPart](../classes/FormFactorPart.md) along each axis.


The FormFactor Enum for [FormFactorPart.FormFactor](../classes/FormFactorPart.md).

Minimum size along a given axis is 1 \* RateOfIncrease for that axis, except
in the case of the "Custom" FormFactor, which has a minimum size of 0.2 along
all axes.


**Deprecation Message:** This item is deprecated as parts no longer contain a FormFactor to determine
their minimum size. The minimum size of all parts now behaves like "Custom" by
default.


## Items

### Symmetric

Increases by a rate of 1 along all axes.


**Value:** 0

### Brick

Increases by a rate of 1 along the x- and z- axes, 1.2 along the y-axis.


**Value:** 1

### Plate

Increases by a rate of 1 along the x- and z- axes, 0.4 along the y-axis.


**Value:** 2

### Custom

Increases by a rate as low as .001 along all axes.


**Value:** 3

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
