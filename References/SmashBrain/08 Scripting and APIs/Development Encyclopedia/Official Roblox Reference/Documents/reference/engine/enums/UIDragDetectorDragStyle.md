---
title: UIDragDetectorDragStyle — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/UIDragDetectorDragStyle.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/UIDragDetectorDragStyle.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# UIDragDetectorDragStyle

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/UIDragDetectorDragStyle.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Used with [UIDragDetector](../classes/UIDragDetector.md) as the paradigm to generate proposed motion,
given a stream of input position vectors.


Used with [UIDragDetector](../classes/UIDragDetector.md) as the paradigm to generate proposed motion,
given a stream of input position vectors.


## Items

### TranslatePlane

2D motion in the plane of the [LayerCollector](../classes/LayerCollector.md).


**Value:** 0

### TranslateLine

1D motion along the detector's [DragAxis](../classes/UIDragDetector.md).


**Value:** 1

### Rotate

By default, rotation about the absolute center position of the detector's
parent [GuiObject](../classes/GuiObject.md). If
[ReferenceUIInstance](../classes/UIDragDetector.md) is set,
rotation happens about that instance's absolute center position.


**Value:** 2

### Scriptable

Calculates desired motion via a custom function provided through
[SetDragStyleFunction()](../classes/UIDragDetector.md).


**Value:** 3

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
