---
title: List and flex layouts — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: ui/list-flex-layouts.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/ui/list-flex-layouts.md
license: CC-BY-4.0 prose; MIT code samples
---

# List and flex layouts

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/ui/list-flex-layouts.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

The [UIListLayout](../reference/engine/classes/UIListLayout.md) positions sibling [GuiObjects](../reference/engine/classes/GuiObject.md) into horizontal rows or vertical columns within their parent container. Whenever you add or remove a sibling object, the layout adjusts accordingly.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UIListLayout-Example.png)



Once you insert a [UIListLayout](../reference/engine/classes/UIListLayout.md), it either overrides or influences the [Position](../reference/engine/classes/GuiObject.md), [Rotation](../reference/engine/classes/GuiObject.md), and/or [Size](../reference/engine/classes/GuiObject.md) of all sibling UI objects, so changes to those properties within the [Properties](../studio/properties.md) window or within a script will not have the normal effect.



## Fill direction

The [FillDirection](../reference/engine/classes/UIListLayout.md) property determines the direction in which the list layout's siblings will render.

[Upstream media: UIListLayouts illustrating FillDirection of either horizontal or vertical.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/classes/UIListLayout/FillDirection.png)

Ordering is determined by the layout's [SortOrder](../reference/engine/classes/UIListLayout.md) property which can be either **ascending numeric**, based on each item's [LayoutOrder](../reference/engine/classes/GuiObject.md) integer value, or **alphanumeric** based on the item's [Name](../reference/engine/classes/Instance.md).

[Upstream media: List layout examples illustrating numerical LayoutOrder sorting or alphanumerical Name sorting.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/classes/UIListLayout/SortOrder.png)



To reverse elements, such as right-to-left ordering in a horizontal list, you'll need to reverse the sorting. For example, if four items are ordered by [LayoutOrder](../reference/engine/classes/GuiObject.md) of `0`, `1`, `2`, `3` respectively, negate each value to form an order of `0`, `-1`, `-2`, `-3`.



## Alignment

The [HorizontalAlignment](../reference/engine/classes/UIListLayout.md) and [VerticalAlignment](../reference/engine/classes/UIListLayout.md) properties determine the respective **X** and **Y** alignment of both the list's siblings in relation to each other and the list's overall bounds within its container. For example, a horizontally-filled list with [VerticalAlignment](../reference/engine/classes/UIListLayout.md) of [Center](../reference/engine/enums/VerticalAlignment.md) centrally aligns the list's siblings with each other **and** centers the list vertically in its container.

[Upstream media: List layout illustrating VerticalAlignment of Center.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/classes/UIListLayout/VerticalAlignment-Center.png)



[HorizontalAlignment](../reference/engine/classes/UIListLayout.md) and [VerticalAlignment](../reference/engine/classes/UIListLayout.md) differ slightly from [item line alignment](#item-line-alignment) in a [flex](#flex-layouts) layout, with which you can align items in the same line without applying the same alignment to the list's overall bounds in its container.



## Wrapping

The [Wraps](../reference/engine/classes/UIListLayout.md) boolean controls whether siblings within the parent container wrap to another line when their default size exceeds the width/height of the container's bounds.

[Upstream media: Diagram showing how Wraps affects how siblings are distributed within the parent container](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/classes/UIListLayout/Wraps.png)

## Padding

The [Padding](../reference/engine/classes/UIListLayout.md) property determines the amount of empty space **between** each list item, set to either a scale (percentage of the container's size in the current direction) or an offset (static spacing value similar to pixel size).



This property does not apply padding **around** the list's overall bounds; see [UIPadding](../reference/engine/classes/UIPadding.md) to apply top, bottom, left, and/or right padding to the contents of the parent.



## Flex layouts

Integrating **flex** into a [UIListLayout](../reference/engine/classes/UIListLayout.md) is a powerful way to [equally fill/distribute](#equal-fill-or-distribution) or [align/stretch](#item-line-alignment) list items across their line, or [flex specific items](#flex-individual-items) across a variable space.



While flex is a powerful tool, you should not apply it to a [UIListLayout](../reference/engine/classes/UIListLayout.md) without purpose, as it adds a slight performance cost above non‑flex, especially when resizing the layout or dynamically adding/removing flex items.

Additionally, a [grid layout](grid-table-layouts.md#grid-layout) may be preferable when items should strictly align to a grid in both the **X** and **Y** directions, since grid layouts enforce a consistent cell size while flex layouts may use a variable number of items per line.



### Equal fill or distribution

When the list layout's [fill direction](#fill-direction) is set to [Horizontal](../reference/engine/enums/FillDirection.md), the [HorizontalFlex](../reference/engine/classes/UIListLayout.md) property specifies how to distribute extra horizontal space in the parent container. Similarly, when the fill direction is set to [Vertical](../reference/engine/enums/FillDirection.md), the [VerticalFlex](../reference/engine/classes/UIListLayout.md) property specifies how to distribute extra vertical space.





### HorizontalFlex




[Upstream media: UIListLayout examples showing how each HorizontalFlex option affects the size and spacing of sibling UI objects.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/classes/UIListLayout/HorizontalFlex-Options.png)






### VerticalFlex




[Upstream media: UIListLayout examples showing how each VerticalFlex option affects the size and spacing of sibling UI objects.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/classes/UIListLayout/VerticalFlex-Options.png)







One practical use of [HorizontalFlex](../reference/engine/classes/UIListLayout.md) is a **tabbed&nbsp;window** interface where flex fills the tab bar equally, regardless of the number of tabs. No approach is easier than flex in this case, because it automatically calculates the width of each tab without developer‑defined width settings, and it automatically adjusts if the number of tabs changes.





### 3 Tabs




[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/classes/UIListLayout/HorizontalFlex-Tabs-3.png)






### 6 Tabs




[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/classes/UIListLayout/HorizontalFlex-Tabs-6.png)







### Item line alignment

The [ItemLineAlignment](../reference/engine/classes/UIListLayout.md) property defines the **cross‑directional** alignment of siblings within a line, letting you align objects of different widths/heights or make objects of lesser width/height fill their entire line.

[Upstream media: Examples of options for ItemLineAlignment in a horizontal fill direction.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/classes/UIListLayout/ItemLineAlignment.png)

One practical use case for [ItemLineAlignment](../reference/engine/classes/UIListLayout.md) is to stretch a series of inconsistently sized tiles to fill their entire row ([Stretch](https://create.roblox.com/docs/reference/engine/enums/ItemLineAlignment.md%29), making the layout more cohesive.





### Uneven Layout




[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/classes/UIListLayout/ItemLineAlignment-Start.png)

Tiles with varying content heights result in an uneven and staggered layout







### Filled Lines




[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/classes/UIListLayout/ItemLineAlignment-Stretch.png)

Tiles stretched to fill their line result in a more even and consistent layout








### Flex individual items

While flexing an entire layout is a powerful utility, certain layouts are more suited to **individual item flexing**. In such layouts, some elements in the list maintain their core size while other items flex to fill variable spaces. One practical usage is a slider bar widget with uniform [labels](labels.md) on both ends and a flexible slider bar that fills the entire width between.

[Upstream media: Example of UIFlexItem applied to a specific GuiObject under control of a UIListLayout.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UIFlexItem-Example.png)

To set one specific list item as flexible, insert a [UIFlexItem](../reference/engine/classes/UIFlexItem.md) as a child of the flexible item, then set its [FlexMode](../reference/engine/classes/UIFlexItem.md) property to [Fill](../reference/engine/enums/UIFlexMode.md), [Grow](../reference/engine/enums/UIFlexMode.md), [Shrink](../reference/engine/enums/UIFlexMode.md), or [Custom](../reference/engine/enums/UIFlexMode.md).



[Upstream media: Example hierarchy of a UIFlexItem parented to a GuiObject under control of a UIListLayout.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UIFlexItem-Hierarchy.png)

Related: [Subject index](../../Indexes/ui.md) · [Reference home](../../INDEX.md)
