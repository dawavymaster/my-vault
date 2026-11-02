---
title: UIDragDetectorBoundingBehavior — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/UIDragDetectorBoundingBehavior.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/UIDragDetectorBoundingBehavior.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# UIDragDetectorBoundingBehavior

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/UIDragDetectorBoundingBehavior.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Used with [UIDragDetector](../classes/UIDragDetector.md) to determine bounding behavior of the dragged
UI object when [UIDragDetector.BoundingUI](../classes/UIDragDetector.md) is set.


Used with [UIDragDetector](../classes/UIDragDetector.md) to determine bounding behavior of the dragged
UI object when [UIDragDetector.BoundingUI](../classes/UIDragDetector.md) is set.


## Items

### Automatic

Mimics **EntireObject** behavior for a UI object that's entirely contained
by the [BoundingUI](../classes/UIDragDetector.md), or else **HitPoint**
for a UI object that's partially outside the
[BoundingUI](../classes/UIDragDetector.md).


**Value:** 0

### EntireObject

Bounds the entire dragged UI object within the
[BoundingUI](../classes/UIDragDetector.md).


**Value:** 1

### HitPoint

Bounds the dragged UI only by the exact hit/grab point and its respective
position after translation/rotation.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
