---
title: UIGridLayout — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/UIGridLayout.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UIGridLayout.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# UIGridLayout

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UIGridLayout.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Positions sibling UI elements by filling rows using the space of the parent UI
element.


A UIGridLayout (not to be confused with the abstract [UIGridStyleLayout](UIGridStyleLayout.md)
from which this class inherits) lays out sibling UI elements in multiple rows
within the parent UI element, adding elements to a row one-by-one until the
next element would not fit. It then continues adding elements in the next row.
A UIGridLayout will take UI elements' [GuiObject.Size](GuiObject.md) and
[GuiObject.Position](GuiObject.md) under control. While under control, these UI
elements' properties will not be editable in the Properties window.

By default, it lays out elements in **ascending** order where lower values
take more priority over higher values, but this can be changed to use
elements' names by changing [UIListLayout.SortOrder](UIListLayout.md) to **Name**. A
UIListLayout will automatically re-layout elements when elements are
added/removed, or if a relevant property changes:
[GuiObject.LayoutOrder](GuiObject.md) or [Instance.Name](Instance.md). This can be triggered
manually by calling [UIGridStyleLayout:ApplyLayout()](UIGridStyleLayout.md), though this is
typically not necessary.

The actual cell sizes are the same for all cells. A UIGridLayout will respect
UI constraints placed with it, such as [UISizeConstraint](UISizeConstraint.md) and
[UIAspectRatioConstraint](UIAspectRatioConstraint.md). Elements in the layout can span multiple
cells if they have a [UISizeConstraint](UISizeConstraint.md) with a
[MinSize](UISizeConstraint.md) set higher than the
[CellSize](UIGridLayout.md). It is possible to limit the number of
elements per row using [UIGridLayout.FillDirectionMaxCells](UIGridLayout.md). If set to
1, it is possible to create a single row of elements (as each element would be
positioned in its own row).

This layout is appropriate when line breaks are OK after arbitrary cells. For
example, a set of inventory spaces is a good use of this layout. If building a
table of values in which a line break is not appropriate in the middle of
tabular data, it might be a better idea to use a [UITableLayout](UITableLayout.md)
instead.


**Inherits:** [UIGridStyleLayout](UIGridStyleLayout.md)

**Memory Category:** Instances

## Properties

### UIGridLayout.AbsoluteCellCount

The number of elements in the grid.


Measures the maximum number of elements in each direction. Read-only.


**Type:** Vector2

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** Unsafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["UI"]

### UIGridLayout.AbsoluteCellSize

The absolute size of each element in the grid.


Provides the size of each element of the grid in offsets. Read-only. Not
affected by any [UIScale](UIScale.md), [UISizeConstraint](UISizeConstraint.md) or
[UIAspectRatioConstraint](UIAspectRatioConstraint.md) applied to any individual element in the
grid.


**Type:** Vector2

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** Unsafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["UI"]

### UIGridLayout.CellPadding

Determines how much space there is between elements in the grid.


(default {0, 5},{0, 5}) Determines how much space there is between
elements in the grid. As with all UDim2s, this space can be both in a
percentage of the parent container's size and raw pixel offset.


**Type:** UDim2

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### UIGridLayout.CellSize

Determines the size of each element in the grid.


(default {0, 100},{0, 100}) Determines the size of each element in the
grid. As with all UDim2s, this size can be both in a percentage of the
parent container's size and raw pixel offset. If the element being size
has a [UIConstraint](UIConstraint.md) then the size will be determined by the
constraint, not the grid.


**Type:** UDim2

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### UIGridLayout.FillDirectionMaxCells

Determines the maximum number of cells that may be used in a row or column
before the next one is started.


FillDirectionMaxCells determines the number of cells in the grid that can
be used before continuing on the next row/column (whether this is a row or
column is dependent on [UIGridStyleLayout.FillDirection](https://create.roblox.com/docs/reference/engine/classes/UIGridStyleLayout.md%29). This
value must be non-negative.

- If set to zero, there is no maximum number of cells that may appear in
  one row/column except for how many can fit within the parent UI element.
- If set to one, this creates a list similar to those created by
  [UIListLayout](UIListLayout.md).


**Type:** int

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### UIGridLayout.StartCorner

Determines from which corner the grid starts laying out UI elements.


StartCorner ([StartCorner](https://create.roblox.com/docs/reference/engine/enums/StartCorner.md%29) determines from which corner the grid
starts laying out UI elements. The grid continues in the
[UIGridStyleLayout.FillDirection](UIGridStyleLayout.md), filling elements one by one until
[UIGridLayout.FIllDirectionMaxCells](UIGridLayout.md) cells have been laid out in
that row/column or if all the parent UI element's space has been occupied
by previous cells.

Above, the potion is the first [ImageLabel](ImageLabel.md), followed by the gem and
the sword. The UIGridLayout is using a [StartCorner](../enums/StartCorner.md) of BottomRight.
The [UIGridStyleLayout.FillDirection](UIGridStyleLayout.md) is Horizontal.


**Type:** StartCorner

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20T-Z.md#uigridlayout) — 5 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
