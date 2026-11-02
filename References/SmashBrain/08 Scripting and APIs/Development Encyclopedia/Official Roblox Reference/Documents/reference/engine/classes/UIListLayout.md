---
title: UIListLayout — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/UIListLayout.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UIListLayout.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# UIListLayout

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UIListLayout.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Positions sibling UI elements in rows or columns within the parent UI
container.


A [UIListLayout](UIListLayout.md) positions sibling UI elements in rows or columns within
the parent UI container, based on the
[FillDirection](UIListLayout.md). The
[Position](GuiObject.md) and [Rotation](GuiObject.md)
properties of each sibling [GuiObject](GuiObject.md) are either ignored or overridden
by the list layout, while each sibling retains its defined
[Size](GuiObject.md) unless the layout is configured to utilize a flex
layout. See [List and Flex Layouts](../../../ui/list-flex-layouts.md) for
further information.

[Upstream media: UIListLayouts illustrating FillDirection of either horizontal
or vertical.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/classes/UIListLayout/FillDirection.png)

To control the layout order of siblings, set
[SortOrder](UIListLayout.md) to either [SortOrder.Name](../enums/SortOrder.md) or
[SortOrder.LayoutOrder](../enums/SortOrder.md), then rename siblings in alphanumerical order or
set their [LayoutOrder](GuiObject.md) value, respectively.
[UIListLayout](UIListLayout.md) will automatically re‑layout elements when elements are
added/removed, or if a sibling's [Name](Instance.md) or
[LayoutOrder](GuiObject.md) changes.

[Upstream media: List layout examples illustrating numerical LayoutOrder
sorting or alphanumerical Name sorting.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/classes/UIListLayout/SortOrder.png)

Padding between siblings is controlled through the
[Padding](UIListLayout.md) property, and wrapping within the parent
container's bounds through the [Wraps](UIListLayout.md) boolean.
Alignment of siblings within the parent container is controlled through
[HorizontalAlignment](UIListLayout.md) and
[VerticalAlignment](UIListLayout.md) unless the layout is
configured to utilize a
[flex layout](../../../ui/list-flex-layouts.md#flex-layouts).

Note that there are performance implications of using a
[flex‑enabled](../../../ui/list-flex-layouts.md#flex-layouts) list layout,
since extra calculations are needed to calculate flex basis sizes, flexed
sizes, and line wrapping. Flex is enabled on a [UIListLayout](UIListLayout.md) when the
following properties are set, or if any [GuiObject](GuiObject.md) sibling has a
[UIFlexItem](UIFlexItem.md) parented to it:

- [HorizontalFlex](UIListLayout.md) and/or
  [VerticalFlex](UIListLayout.md) are **not** set to
  [UIFlexAlignment.None](../enums/UIFlexAlignment.md).
- [ItemLineAlignment](UIListLayout.md) is **not** set to
  [ItemLineAlignment.Automatic](../enums/ItemLineAlignment.md).
- [Wraps](UIListLayout.md) is `true`.


**Inherits:** [UIGridStyleLayout](UIGridStyleLayout.md)

**Memory Category:** Instances

## Properties

### UIListLayout.HorizontalFlex

Controls how to distribute extra horizontal space.


When the list layout's [FillDirection](UIListLayout.md) is
set to [FillDirection.Horizontal](../enums/FillDirection.md), the
[HorizontalFlex](UIListLayout.md) property specifies how
to distribute extra horizontal space in the parent container.

<table size="small">
  <thead>
    <tr>
      <th>Setting</th>
      <th>Sibling Behavior</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><code>Enum.UIFlexAlignment.None|None</code></td>
      <td>No flex behavior; siblings maintain their defined width.</td>
    </tr>
    <tr>
      <td><code>Enum.UIFlexAlignment.Fill|Fill</code></td>
      <td>Siblings resize horizontally to fill the entire parent container, overriding their defined width. The number of siblings in a row remain unchanged; for example, if three siblings fit horizontally within the container's width under the <code>Enum.UIFlexAlignment.None|None</code> setting, those three siblings will resize to fill the entire width.</td>
    </tr>
    <tr>
      <td><code>Enum.UIFlexAlignment.SpaceAround|SpaceAround</code></td>
      <td>Siblings maintain their defined width. Equal spacing is added on both sides of each sibling.</td>
    </tr>
    <tr>
      <td><code>Enum.UIFlexAlignment.SpaceBetween|SpaceBetween</code></td>
      <td>Siblings maintain their defined width. Equal spacing is added <b>between</b> siblings, but no additional space is added <b>around</b> siblings.</td>
    </tr>
    <tr>
      <td><code>Enum.UIFlexAlignment.SpaceEvenly|SpaceEvenly</code></td>
      <td>Siblings maintain their defined width. Equal spacing is added both <b>between</b> and <b>around</b> siblings.</td>
    </tr>
  </tbody>
</table>

[Upstream media: UIListLayout examples showing how each HorizontalFlex option affects the size and spacing of sibling UI objects.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/classes/UIListLayout/HorizontalFlex-Options.png)

##### Cross-Direction Behavior

In **vertical** list layouts
([FillDirection](UIListLayout.md) set to
[FillDirection.Vertical](https://create.roblox.com/docs/reference/engine/enums/FillDirection.md%29), the
[HorizontalFlex](UIListLayout.md) property specifies how
to distribute the siblings across the **horizontal cross‑direction**. In
such layouts, a setting of [UIFlexAlignment.Fill](../enums/UIFlexAlignment.md) makes the siblings
fill the entire horizontal space while vertical spacing adheres to
[VerticalFlex](UIListLayout.md).

[Upstream media: Diagram showing how HorizontalFlex affects the horizontal size of sibling UI objects when the UIListLayout fill direction is set to vertical.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/classes/UIListLayout/HorizontalFlex-Cross-Direction.png)

##### AutomaticSize Interaction

If [GuiObject.AutomaticSize](GuiObject.md) is enabled for a child of the
[UIListLayout](UIListLayout.md) in the
[FillDirection](UIListLayout.md), it is interpreted as
"automatic flex basis" and it defines the size of the [GuiObject](GuiObject.md)
from which it can grow or shrink.

If [GuiObject.AutomaticSize](GuiObject.md) is enabled for a child of the
[UIListLayout](UIListLayout.md) in the **cross‑direction**, it is interpreted as
"automatic cross size" and it defines the minimum size needed to contain
all the child's content in the cross‑direction.


**Type:** UIFlexAlignment

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Alignment

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### UIListLayout.ItemLineAlignment

In a flex layout, defines the **cross-directional** alignment of siblings
within a line.


In a [flex layout](../../../ui/list-flex-layouts.md#flex-layouts), defines
the **cross-directional** alignment of siblings within a line. See
[ItemLineAlignment](../enums/ItemLineAlignment.md) for visual examples.

<table size="small">
  <thead>
    <tr>
      <th>Setting</th>
      <th>Sibling Behavior</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><code>Enum.ItemLineAlignment.Automatic|Automatic</code></td>
      <td>Aligns the layout's siblings or the specific <code>Class.UIFlexItem</code> parent to the layout's <code>Class.UIListLayout.HorizontalAlignment|HorizontalAlignment</code> or <code>Class.UIListLayout.VerticalAlignment|VerticalAlignment</code>, depending on its <code>Class.UIListLayout.FillDirection|FillDirection</code>.</td>
    </tr>
    <tr>
      <td><code>Enum.ItemLineAlignment.Start|Start</code></td>
      <td>Aligns the layout's siblings or the specific <code>Class.UIFlexItem</code> parent to the line's <b>top</b> in a horizontal fill or the line's <b>left</b> in a vertical fill.</td>
    </tr>
    <tr>
      <td><code>Enum.ItemLineAlignment.Center|Center</code></td>
      <td>Aligns the layout's siblings or the specific <code>Class.UIFlexItem</code> parent to the line's <b>center</b> in either a horizontal or vertical fill.</td>
    </tr>
    <tr>
      <td><code>Enum.ItemLineAlignment.End|End</code></td>
      <td>Aligns the layout's siblings or the specific <code>Class.UIFlexItem</code> parent to the line's <b>bottom</b> in a horizontal fill or the line's <b>right</b> in a vertical fill.</td>
    </tr>
    <tr>
      <td><code>Enum.ItemLineAlignment.Stretch|Stretch</code></td>
      <td>Stretches the layout's siblings or the specific <code>Class.UIFlexItem</code> parent to fill the entire cross‑direction of the line in either a horizontal or vertical fill.</td>
    </tr>
  </tbody>
</table>

[Upstream media: Examples of options for ItemLineAlignment in a horizontal fill direction.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/classes/UIListLayout/ItemLineAlignment.png)


**Type:** ItemLineAlignment

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Alignment

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### UIListLayout.Padding

Amount of free space between each element.


Determines the amount of free space between each element, set to either a
scale (percentage of the parent's size in the current direction) or an
offset (static spacing value similar to pixel size).


**Type:** UDim

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### UIListLayout.VerticalFlex

Controls how to distribute extra vertical space.


When the list layout's [FillDirection](UIListLayout.md) is
set to [FillDirection.Vertical](../enums/FillDirection.md), the
[VerticalFlex](UIListLayout.md) property specifies how to
distribute extra vertical space in the parent container.

<table size="small">
  <thead>
    <tr>
      <th>Setting</th>
      <th>Sibling Behavior</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><code>Enum.UIFlexAlignment.None|None</code></td>
      <td>No flex behavior; siblings maintain their defined height.</td>
    </tr>
    <tr>
      <td><code>Enum.UIFlexAlignment.Fill|Fill</code></td>
      <td>Siblings resize vertically to fill the entire parent container, overriding their defined height. The number of siblings in a column remain unchanged; for example, if three siblings fit vertically within the container's height under the <code>Enum.UIFlexAlignment.None|None</code> setting, those three siblings will resize to fill the entire height.</td>
    </tr>
    <tr>
      <td><code>Enum.UIFlexAlignment.SpaceAround|SpaceAround</code></td>
      <td>Siblings maintain their defined height. Equal spacing is added on both sides of each sibling.</td>
    </tr>
    <tr>
      <td><code>Enum.UIFlexAlignment.SpaceBetween|SpaceBetween</code></td>
      <td>Siblings maintain their defined height. Equal spacing is added <b>between</b> siblings, but no additional space is added <b>around</b> siblings.</td>
    </tr>
    <tr>
      <td><code>Enum.UIFlexAlignment.SpaceEvenly|SpaceEvenly</code></td>
      <td>Siblings maintain their defined height. Equal spacing is added both <b>between</b> and <b>around</b> siblings.</td>
    </tr>
  </tbody>
</table>

[Upstream media: UIListLayout examples showing how each VerticalFlex option affects the size and spacing of sibling UI objects.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/classes/UIListLayout/VerticalFlex-Options.png)

##### Cross-Direction Behavior

In **horizontal** list layouts
([FillDirection](UIListLayout.md) set to
[FillDirection.Horizontal](https://create.roblox.com/docs/reference/engine/enums/FillDirection.md%29), the
[VerticalFlex](UIListLayout.md) property specifies how to
distribute the siblings across the **vertical cross direction**. In such
layouts, a setting of [UIFlexAlignment.Fill](../enums/UIFlexAlignment.md) makes the siblings fill
the entire vertical space while horizontal spacing adheres to
[HorizontalFlex](UIListLayout.md).

[Upstream media: Diagram showing how VerticalFlex affects the vertical size of sibling UI objects when the UIListLayout fill direction is set to horizontal.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/classes/UIListLayout/VerticalFlex-Cross-Direction.png)

##### AutomaticSize Interaction

If [GuiObject.AutomaticSize](GuiObject.md) is enabled for a child of the
[UIListLayout](UIListLayout.md) in the
[FillDirection](UIListLayout.md), it is interpreted as
"automatic flex basis" and it defines the size of the [GuiObject](GuiObject.md)
from which it can grow or shrink.

If [GuiObject.AutomaticSize](GuiObject.md) is enabled for a child of the
[UIListLayout](UIListLayout.md) in the **cross‑direction**, it is interpreted as
"automatic cross size" and it defines the minimum size needed to contain
all the child's content in the cross‑direction.


**Type:** UIFlexAlignment

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Alignment

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### UIListLayout.Wraps

Controls whether siblings within the parent container wrap.


Controls whether siblings within the parent container wrap to another line
when their default size exceeds the width/height of the container's
bounds.

[Upstream media: Diagram showing how Wraps affects how siblings are distributed within the parent container](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/classes/UIListLayout/Wraps.png)


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20T-Z.md#uilistlayout) — 5 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
