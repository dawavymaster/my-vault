---
title: StrokeSizingMode — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/StrokeSizingMode.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/StrokeSizingMode.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# StrokeSizingMode

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/StrokeSizingMode.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Used by [UIStroke.StrokeSizingMode](../classes/UIStroke.md) to determine whether the stroke's
[Thickness](../classes/UIStroke.md) will be measured in pixels or be relative
to the parent.


Used by [UIStroke.StrokeSizingMode](../classes/UIStroke.md) to determine whether the stroke's
[Thickness](../classes/UIStroke.md) will be measured in pixels or be relative
to the parent.


## Items

### FixedSize

[Thickness](../classes/UIStroke.md) is measured in pixels.


**Value:** 0

### ScaledSize

[Thickness](../classes/UIStroke.md) is relative to minimum parent width
or height. If stroke is on text, thickness is relative to font size.


**Value:** 1

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
