---
title: UIDragDetectorDragSpace — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/UIDragDetectorDragSpace.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/UIDragDetectorDragSpace.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# UIDragDetectorDragSpace

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/UIDragDetectorDragSpace.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Used with [DragDetector](../classes/DragDetector.md) to set the paradigm which defines the space of
inputs/outputs from a custom drag function.


Used with [DragDetector](../classes/DragDetector.md) to set the paradigm which defines the space of
inputs/outputs from a custom drag function registered through
[SetDragStyleFunction()](../classes/UIDragDetector.md) or
[AddConstraintFunction()](../classes/UIDragDetector.md).


## Items

### Parent

Designates the input and return values' space as the local space of the
detector's parent [GuiObject](../classes/GuiObject.md).


**Value:** 0

### LayerCollector

Designates the input and return values' space as that of the
[LayerCollector](../classes/LayerCollector.md).


**Value:** 1

### Reference

Designates the input and return values' space as that of the
[ReferenceUIInstance](../classes/UIDragDetector.md). For
[DragRelativity](../classes/UIDragDetector.md) and
[DragUDim2](../classes/UIDragDetector.md) purposes, the `(0, 0)` origin
is the absolute center position of the
[ReferenceUIInstance](../classes/UIDragDetector.md).

If [ReferenceUIInstance](../classes/UIDragDetector.md) is not
`nil`, this will behave the same as **Parent**.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
