---
title: UITableLayout — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/UITableLayout.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UITableLayout.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# UITableLayout

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UITableLayout.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Lays out sibling UI elements and their child UI elements as rows/columns and
cells in a table.


A UITableLayout lays out sibling UI elements as rows in a table. Child UI
elements (the table cells) of these rows are then arranged in columns (within
rows). Each cell within a row has the same height, and each cell within a
column has the same width.

By changing the [UIGridStyleLayout.FillDirection](UIGridStyleLayout.md), sibling UI elements
can act as columns instead.

When applied, a UITableLayout will take control of sibling and cell elements'
[GuiObject.Size](GuiObject.md) and [GuiObject.Position](GuiObject.md). Changing these in the
Properties window is still possible will not produce any effect.

Dimensions of the cells in the resulting table are controlled by the parent UI
element's dimensions. Unless [UITableLayout.FillEmptySpaceColumns](UITableLayout.md) or
[UITableLayout.FillEmptySpaceRows](UITableLayout.md) is enabled, the cell dimensions will
be that of the parent UI element (and thus tables with more than one cell
extend outside of their parent).

Cells will continue to respect [UISizeConstraint](UISizeConstraint.md) objects within them.
In other words, setting [UISizeConstraint.MinSize](UISizeConstraint.md) on
[UISizeConstraints](UISizeConstraint.md) within the header cells can
determine the size of the rest of the cells. If
[UISizeConstraint.MaxSize](UISizeConstraint.md) restricts a cell's size from filling the
allotted space (i.e. another row/column is wider than it), it will align to
the top-left.


**Inherits:** [UIGridStyleLayout](UIGridStyleLayout.md)

**Memory Category:** Instances

**Code Samples:** ["Build-UI-Table"]

## Properties

### UITableLayout.FillEmptySpaceColumns

Determines whether cells are sized such that they occupy the horizontal
space of the parent UI element.


FillEmptySpaceColumns determines whether cells' X size are set such that
the entire horizontal space of the parent UI element is used. Enabling
this is useful for making sure your table takes up a more easily
predictable amount of horizontal space (the X-axis size of the parent UI
element). It is still possible that a [UISizeConstraint](UISizeConstraint.md) applied to
cells will cause underflow/overflow.

When enabling this property, the column widths will be approximately equal
to the parent's [GuiBase2d.AbsoluteSize](GuiBase2d.md).X component divided by the
number of columns (not accounting for padding or other factors).


**Code Samples:** ["Build-UI-Table"]

**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### UITableLayout.FillEmptySpaceRows

Determines whether cells are sized such that they occupy the vertical
space of the parent UI element.


FillEmptySpaceRows determines whether cells' Y size are set such that the
entire vertical space of the parent UI element is used. Enabling this is
useful for making sure your table takes up a more easily predictable
amount of vertical space (the Y-axis size of the parent UI element). It is
still possible that a [UISizeConstraint](UISizeConstraint.md) applied to cells will cause
underflow/overflow.

When enabling this property, the row heights will be approximately equal
to the parent's [GuiBase2d.AbsoluteSize](GuiBase2d.md).Y component divided by the
number of rows (not accounting for padding or other factors).


**Code Samples:** ["Build-UI-Table"]

**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### UITableLayout.MajorAxis

Determines whether sibling UI elements are treated as rows or columns.


MajorAxis determines whether sibling UI elements are treated as rows or
columns.


**Code Samples:** ["Build-UI-Table"]

**Type:** TableMajorAxis

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### UITableLayout.Padding

Determines the empty space between cells.


Padding will position elements with extra space between them. This can be
done using Scale or Offset components of UDim2. Negative values can bring
elements closer together. When non-zero, the sibling UI elements may be
visible between the cells contained within them.


**Code Samples:** ["Build-UI-Table"]

**Type:** UDim2

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20T-Z.md#uitablelayout) — 4 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
