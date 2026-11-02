---
title: FieldOfViewMode — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/FieldOfViewMode.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/FieldOfViewMode.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# FieldOfViewMode

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/FieldOfViewMode.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Determines which field-of-view angle a [Camera](../classes/Camera.md) holds constant when the
viewport is resized.


[FieldOfViewMode](FieldOfViewMode.md) controls which field-of-view (FOV) measurement the
[Camera](../classes/Camera.md) treats as invariant when the viewport dimensions change. When
the viewport is resized, the engine recalculates the other FOV values to keep
the chosen axis constant. Used by
[FieldOfViewMode](../classes/Camera.md), which defaults to
[FieldOfViewMode.Vertical](FieldOfViewMode.md).


## Items

### Vertical

The camera holds its vertical field of view constant when the viewport is
resized.


**Value:** 0

### Diagonal

The camera holds its diagonal field of view constant when the viewport is
resized.


**Value:** 1

### MaxAxis

The camera holds the field of view along the longer viewport axis constant
when the viewport is resized.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
