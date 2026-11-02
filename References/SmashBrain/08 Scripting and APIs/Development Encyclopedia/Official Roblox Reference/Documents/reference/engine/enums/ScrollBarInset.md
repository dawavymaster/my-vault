---
title: ScrollBarInset — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/ScrollBarInset.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ScrollBarInset.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ScrollBarInset

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ScrollBarInset.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

This enum is used with [ScrollingFrame.HorizontalScrollBarInset](../classes/ScrollingFrame.md) and
[ScrollingFrame.VerticalScrollBarInset](../classes/ScrollingFrame.md) to indicate whether the canvas
should be inset by
[ScrollBarThickness](../classes/ScrollingFrame.md) for the
respective scroll bar.


This enum is used with [ScrollingFrame.HorizontalScrollBarInset](../classes/ScrollingFrame.md) and
[ScrollingFrame.VerticalScrollBarInset](../classes/ScrollingFrame.md) to indicate whether the canvas
should be inset by
[ScrollBarThickness](../classes/ScrollingFrame.md) for the
respective scroll bar.


## Items

### None

The canvas will never be inset for the respective scroll bar.


**Value:** 0

### ScrollBar

The canvas will only be inset if the respective scroll bar is showing.


**Value:** 1

### Always

The canvas will always be inset for the respective scroll bar, regardless
of whether that scroll bar is showing.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
