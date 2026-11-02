---
title: AlignType — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/AlignType.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AlignType.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# AlignType

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AlignType.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

An enum that specifies how the constraint will attempt to align the body
associated with the constraint.


An enum that specifies how the constraint will attempt to align the body
associated with the constraint and attachment. Depending on the configuration,
it can be used to align specific axes to be parallel, perpendicular, or to
look at a specific point.


## Items

### Parallel

**Value:** 0

**Tags:** ["Deprecated"]

**Deprecation Message:** Use **PrimaryAxisParallel** instead.


### Perpendicular

**Value:** 1

**Tags:** ["Deprecated"]

**Deprecation Message:** Use **PrimaryAxisPerpendicular** instead.


### PrimaryAxisParallel

Aligns the primary axis to be parallel to the axis given by
[Constraint.Attachment1](../classes/Constraint.md).


**Value:** 2

### PrimaryAxisPerpendicular

Aligns the primary axis to be perpendicular to the axis given by
[Constraint.Attachment1](../classes/Constraint.md).


**Value:** 3

### PrimaryAxisLookAt

Aligns the primary axis to look at the point given by
[Constraint.Attachment1](../classes/Constraint.md) or the
[AlignOrientation.LookAtPosition](../classes/AlignOrientation.md).


**Value:** 4

### AllAxes

Aligns all of the axes of [Constraint.Attachment0](../classes/Constraint.md) to the axes given
by [Constraint.Attachment1](../classes/Constraint.md) or to the target orientation provided by
[AlignOrientation.PrimaryAxis](../classes/AlignOrientation.md) and
[AlignOrientation.SecondaryAxis](../classes/AlignOrientation.md).


**Value:** 5

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
