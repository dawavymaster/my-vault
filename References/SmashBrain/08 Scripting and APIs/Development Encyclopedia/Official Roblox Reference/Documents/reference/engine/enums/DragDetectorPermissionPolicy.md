---
title: DragDetectorPermissionPolicy — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/DragDetectorPermissionPolicy.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/DragDetectorPermissionPolicy.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# DragDetectorPermissionPolicy

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/DragDetectorPermissionPolicy.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Used to control the permission level for which players can interact with a
[DragDetector](../classes/DragDetector.md).


Used to control the permission level for which players can interact with a
[DragDetector](../classes/DragDetector.md) through its
[PermissionPolicy](../classes/DragDetector.md) property.


## Items

### Nobody

No players can interact with the [DragDetector](../classes/DragDetector.md).


**Value:** 0

### Everybody

All players can interact with the [DragDetector](../classes/DragDetector.md).


**Value:** 1

### Scriptable

Invokes the function registered via
[DragDetector:SetPermissionPolicyFunction()](../classes/DragDetector.md), enabling/disabling the
detector based on whether the function returns `true` or `false`.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
