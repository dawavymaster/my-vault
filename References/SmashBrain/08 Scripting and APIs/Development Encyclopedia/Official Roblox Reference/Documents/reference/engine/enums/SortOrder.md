---
title: SortOrder — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/SortOrder.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/SortOrder.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# SortOrder

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/SortOrder.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Used by [UIGridStyleLayout.SortOrder](../classes/UIGridStyleLayout.md) to order the elements in the
layout.


Used by [UIGridStyleLayout.SortOrder](../classes/UIGridStyleLayout.md) to order the elements in the
layout.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/classes/UIListLayout/SortOrder.png)


## Items

### Name

Elements are ordered by their [Instance.Name](../classes/Instance.md) in alphanumeric order.


**Value:** 0

### Custom

Elements are ordered by the function passed to
[UIGridStyleLayout:SetCustomSortFunction()](../classes/UIGridStyleLayout.md).


**Value:** 1

**Tags:** ["Deprecated"]

### LayoutOrder

Elements are ordered by [GuiObject.LayoutOrder](../classes/GuiObject.md) in ascending order;
for example `0` will be placed before `1`.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
