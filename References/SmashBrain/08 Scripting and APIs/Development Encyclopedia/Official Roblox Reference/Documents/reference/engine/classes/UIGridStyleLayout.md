---
title: UIGridStyleLayout — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/UIGridStyleLayout.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UIGridStyleLayout.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# UIGridStyleLayout

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UIGridStyleLayout.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

The base class for grid style UI layouts.


The base class for grid style UI layouts.


**Inherits:** [UILayout](UILayout.md)

**Descendants:** [UIGridLayout](UIGridLayout.md), [UIListLayout](UIListLayout.md), [UIPageLayout](UIPageLayout.md), [UITableLayout](UITableLayout.md)

**Tags:** ["NotCreatable", "NotBrowsable"]

**Memory Category:** Instances

## Properties

### UIGridStyleLayout.AbsoluteContentSize

The absolute size of space being taken up by the grid layout.


The **AbsoluteContentSize** property of a [UIGridStyleLayout](UIGridStyleLayout.md)
reveals how much space the elements of the grid are taking up, including
any padding created by the grid. This property is particularly useful to
size containers of grids such as [Frames](Frame.md) to make sure they
aren't any larger than the grid itself.

This property updates as soon as it's read. It will not fire a
[Object.Changed](Object.md) event immediately after the UI has changed, but if
the value is read, it will become current and a [Object.Changed](Object.md)
event will fire on the next render step.


**Type:** Vector2

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** Unsafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["UI"]

### UIGridStyleLayout.FillDirection

Determines the axis in which UI objects are laid out.


The **FillDirection** property determines the axis in which UI elements
are laid out. [FillDirection.Horizontal](../enums/FillDirection.md) arranges objects from left
to right, while [FillDirection.Vertical](../enums/FillDirection.md) arranges objects from top to
bottom. To reverse elements, such as to arrange right to left, you'll need
to reverse the sorting; for example by negating the child UI objects'
[GuiObject.LayoutOrder](GuiObject.md) values when
[UIGridStyleLayout.SortOrder](UIGridStyleLayout.md) is set to
[SortOrder.LayoutOrder](../enums/SortOrder.md).

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/classes/UIListLayout/FillDirection.png)


**Type:** FillDirection

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### UIGridStyleLayout.HorizontalAlignment

Determines the horizontal alignment of UI elements within the parent
element.


The **HorizontalAlignment** property determines the **X** axis alignment
of the grid of UI elements, much like [TextLabel.TextXAlignment](TextLabel.md)
does with [TextLabel.Text](TextLabel.md).


**Type:** HorizontalAlignment

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Alignment

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### UIGridStyleLayout.SortOrder

Determines the order in which child UI objects are placed in a layout.


The **SortOrder** property determines the order in which child UI objects
are placed in a layout.

For [SortOrder.LayoutOrder](../enums/SortOrder.md), an ascending sort is used on the
[LayoutOrder](GuiObject.md) property of child UI objects. If
two children share the same [LayoutOrder](GuiObject.md),
whichever was added sooner to the parent object takes precedence.

For [SortOrder.Name](../enums/SortOrder.md), an alphanumeric sort is used on the
[Instance.Name](Instance.md) of the child UI objects.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/classes/UIListLayout/SortOrder.png)


**Type:** SortOrder

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### UIGridStyleLayout.VerticalAlignment

Determines the vertical alignment of UI elements within the parent
element.


The **VerticalAlignment** property determines the **Y** axis alignment of
the grid of UI elements, much like [TextLabel.TextYAlignment](TextLabel.md) does
with [TextLabel.Text](TextLabel.md).


**Type:** VerticalAlignment

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Alignment

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

## Methods

### UIGridStyleLayout:ApplyLayout

Force re-layout of sibling UI elements.


The ApplyLayout method forces sibling UI elements to be re-laid out in
case the sorting criteria may have changed (such as when
[UIGridStyleLayout.SortOrder](UIGridStyleLayout.md) is set to Custom, and the
[UIGridStyleLayout:SetCustomSortFunction()](UIGridStyleLayout.md) behavior changed).
Re-layouts automatically happen when UI elements are added/removed, or
their [Instance.Name](Instance.md) or [GuiObject.LayoutOrder](GuiObject.md) change.

The manner in which sibling UI elements are laid out is dependent on the
implementation of this abstract class. In other words, a concrete class
like [UIListLayout](UIListLayout.md) or [UIGridLayout](UIGridLayout.md) is responsible for the
actual element positioning.


**Code Samples:** ["UI-Sort-Order"]

**Returns**

- result (`()`): 

**Tags:** ["Deprecated"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["UI"]

### UIGridStyleLayout:SetCustomSortFunction

Sets the function used to determine the order of elements when SortOrder
is set to Custom.


This method is deprecated. Use [UIGridStyleLayout.SortOrder](UIGridStyleLayout.md)
instead.

The function should take two arguments (each will be an [Instance](Instance.md)
child to compare), and return true if a comes before b, otherwise return
false. In other words, use this function the same way you would use a '
function. The sorting should be deterministic, otherwise sort will fail
and fall back to name order.


**Parameters**

- function (`Function`): 

**Returns**

- result (`()`): 

**Tags:** ["Deprecated"]

**Deprecation Message:** This method is deprecated in favor of using other SortOrder means, such as
by Name or LayoutOrder.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["UI"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20T-Z.md#uigridstylelayout) — 7 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
