---
title: WeldConstraintPreserve — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/WeldConstraintPreserve.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/WeldConstraintPreserve.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# WeldConstraintPreserve

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/WeldConstraintPreserve.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Controls which [WeldConstraints](../classes/WeldConstraint.md) are included in the
recommendation table returned by
[GeometryService:CalculateConstraintsToPreserve()](../classes/GeometryService.md).


Controls which [WeldConstraints](../classes/WeldConstraint.md) are included in the
recommendation table returned by
[GeometryService:CalculateConstraintsToPreserve()](../classes/GeometryService.md) after a solid
modeling operation such as [GeometryService:UnionAsync()](../classes/GeometryService.md),
[GeometryService:SubtractAsync()](../classes/GeometryService.md), or
[GeometryService:IntersectAsync()](../classes/GeometryService.md). Pass this enum as the
`weldConstraintPreserve` key inside the `options` dictionary argument to that
method. The default value used when no option is specified is
[WeldConstraintPreserve.Touching](WeldConstraintPreserve.md).


## Items

### All

All [WeldConstraints](../classes/WeldConstraint.md) will be returned in the
recommended table.


**Value:** 0

### None

[WeldConstraints](../classes/WeldConstraint.md) will be ignored and not returned in
the recommended table.


**Value:** 1

### Touching

Only [WeldConstraints](../classes/WeldConstraint.md) that connect touching parts in
the performed operation will be returned in the recommended table.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
