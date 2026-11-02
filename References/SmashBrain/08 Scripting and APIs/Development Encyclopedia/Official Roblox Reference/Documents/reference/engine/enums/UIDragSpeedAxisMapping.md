---
title: UIDragSpeedAxisMapping — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/UIDragSpeedAxisMapping.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/UIDragSpeedAxisMapping.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# UIDragSpeedAxisMapping

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/UIDragSpeedAxisMapping.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Used with [UIDragDetector.UIDragSpeedAxisMapping](../classes/UIDragDetector.md) to determine the
**X**/**Y** dimension dragging speeds.


Used with [UIDragDetector.UIDragSpeedAxisMapping](../classes/UIDragDetector.md) to determine the
**X**/**Y** dimension dragging speeds, based on the detector's
[SelectionModeDragSpeed](../classes/UIDragDetector.md).


## Items

### XY

Default setting for a detector's
[UIDragSpeedAxisMapping](../classes/UIDragDetector.md) where
the **X** and **Y** axis speeds are based off the **X** and **Y**
[Scale](https://create.roblox.com/docs/reference/engine/datatypes/UDim.md%29/%5BOffset%5D%28../datatypes/UDim) values
respectively.


**Value:** 0

### XX

Both the **X** and **Y** axis speeds are based off the **X** axis for
[Scale](../datatypes/UDim.md), while the [Offset](../datatypes/UDim.md)
values still apply to their respective axis.


**Value:** 1

### YY

Both the **X** and **Y** axis speeds are based off the **Y** axis for
[Scale](../datatypes/UDim.md), while the [Offset](../datatypes/UDim.md)
values still apply to their respective axis.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
