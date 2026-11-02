---
title: BulkMoveMode — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/BulkMoveMode.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/BulkMoveMode.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# BulkMoveMode

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/BulkMoveMode.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Determines the set of property changed events that fire when parts are moved
by [WorldRoot:BulkMoveTo()](../classes/WorldRoot.md).


Determines which property [Changed](../classes/Object.md) events fire when
[WorldRoot:BulkMoveTo()](../classes/WorldRoot.md) repositions parts. Passing
[BulkMoveMode.FireCFrameChanged](BulkMoveMode.md) instead of
[BulkMoveMode.FireAllEvents](BulkMoveMode.md) reduces per-part event overhead by
suppressing [Position](../classes/BasePart.md),
[Orientation](../classes/BasePart.md), and
[Rotation](../classes/BasePart.md) changed signals while still firing the
[CFrame](../classes/BasePart.md) changed signal. The default value of the
`eventMode` parameter in [WorldRoot:BulkMoveTo()](../classes/WorldRoot.md) is
[BulkMoveMode.FireAllEvents](BulkMoveMode.md).


## Items

### FireAllEvents

Every property changed event fires for each moved part, including
[CFrame](../classes/BasePart.md), [Position](../classes/BasePart.md),
[Orientation](../classes/BasePart.md), and
[Rotation](../classes/BasePart.md).


**Value:** 0

### FireCFrameChanged

Only the [CFrame](../classes/BasePart.md) property changed event fires for
each moved part; [Position](../classes/BasePart.md),
[Orientation](../classes/BasePart.md), and
[Rotation](../classes/BasePart.md) changed events are suppressed.


**Value:** 1

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
