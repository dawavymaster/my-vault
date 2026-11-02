---
title: ItemLineAlignment — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/ItemLineAlignment.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ItemLineAlignment.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ItemLineAlignment

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ItemLineAlignment.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Used for [UIListLayout.ItemLineAlignment](../classes/UIListLayout.md) and
[UIFlexItem.ItemLineAlignment](../classes/UIFlexItem.md) in a flex layout to define the
cross-directional alignment of siblings or the parent within a line.


In a [flex layout](../../../ui/list-flex-layouts.md#flex-layouts), this enum
is used for the [ItemLineAlignment](../classes/UIListLayout.md)
property of the [UIListLayout](../classes/UIListLayout.md) to define the **cross-directional**
alignment of siblings within a line. It is also used for the
[ItemLineAlignment](../classes/UIFlexItem.md) property of a specific
[UIFlexItem](../classes/UIFlexItem.md) to define the cross-directional alignment of the parent
[GuiObject](../classes/GuiObject.md) within the line.

[Upstream media: Examples of options for ItemLineAlignment in a horizontal
fill direction.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/classes/UIListLayout/ItemLineAlignment.png)


## Items

### Automatic

Aligns the siblings of the [UIListLayout](../classes/UIListLayout.md) or the specific
[UIFlexItem](../classes/UIFlexItem.md) parent to the layout's
[HorizontalAlignment](../classes/UIListLayout.md) or
[VerticalAlignment](../classes/UIListLayout.md), depending on its
[FillDirection](../classes/UIListLayout.md). If
[HorizontalFlex](../classes/UIListLayout.md) or
[VerticalFlex](../classes/UIListLayout.md) is enabled for the
[UIListLayout](../classes/UIListLayout.md) cross‑direction, `Stretch` will be used for that
direction.


**Value:** 0

### Start

Aligns the siblings of the [UIListLayout](../classes/UIListLayout.md) or the specific
[UIFlexItem](../classes/UIFlexItem.md) parent to the line's **top** in a horizontal fill or
the line's **left** in a vertical fill.


**Value:** 1

### Center

Aligns the siblings of the [UIListLayout](../classes/UIListLayout.md) or the specific
[UIFlexItem](../classes/UIFlexItem.md) parent to the line's **center** in either a horizontal
or vertical fill.


**Value:** 2

### End

Aligns the siblings of the [UIListLayout](../classes/UIListLayout.md) or the specific
[UIFlexItem](../classes/UIFlexItem.md) parent to the line's **bottom** in a horizontal fill or
the line's **right** in a vertical fill.


**Value:** 3

### Stretch

Stretches the siblings of the [UIListLayout](../classes/UIListLayout.md) or the specific
[UIFlexItem](../classes/UIFlexItem.md) parent to fill the entire cross‑direction of the line
in either a horizontal or vertical fill.


**Value:** 4

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
