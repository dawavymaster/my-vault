---
title: UIFlexItem — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/UIFlexItem.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UIFlexItem.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# UIFlexItem

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UIFlexItem.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Defines flex behavior for a [GuiObject](GuiObject.md) within a [UIListLayout](UIListLayout.md).


The [UIFlexItem](UIFlexItem.md) object defines flex behavior for its parent
[GuiObject](GuiObject.md) under the control of a [UIListLayout](UIListLayout.md). The defined
flex behavior overrides that of the controlling [UIListLayout](UIListLayout.md), letting
you configure flex behavior on a per‑object basis where necessary.

[Upstream media: Example of UIFlexItem applied to a specific GuiObject under control of a UIListLayout.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UIFlexItem-Example.png)

[Upstream media: Example hierarchy of a UIFlexItem parented to a GuiObject under control of a UIListLayout.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UIFlexItem-Hierarchy.png)


**Inherits:** [UIComponent](UIComponent.md)

**Memory Category:** Instances

## Properties

### UIFlexItem.FlexMode

How the parent [GuiObject](GuiObject.md) grows or shrinks with available space in
the flex layout container.


[UIFlexMode](../enums/UIFlexMode.md) value which defines how the parent [GuiObject](GuiObject.md)
grows or shrinks with available space in the
[flex layout](../../../ui/list-flex-layouts.md#flex-layouts) container.

When the container's size is **larger** than the flex line's combined
basis size, a value of [UIFlexMode.Grow](../enums/UIFlexMode.md) sets an effective `1:0`
grow‑shrink ratio on the parent [GuiObject](GuiObject.md). Objects set to
[UIFlexMode.Grow](../enums/UIFlexMode.md) never shrink below their basis size, so overflow
may occur if the container becomes smaller than the line's combined basis
size.

[Upstream media: Diagram showing two items in a line with FlexMode set to Grow.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/classes/UIListLayout/FlexMode-Grow.png)

When the container's size is **smaller** than the flex line's combined
basis size and the controlling [UIListLayout](UIListLayout.md) is **not** set to wrap
(resulting in overflow), a value of [UIFlexMode.Shrink](../enums/UIFlexMode.md) sets an
effective `0:1` grow‑shrink ratio on the parent [GuiObject](GuiObject.md). Objects
set to [UIFlexMode.Shrink](../enums/UIFlexMode.md) never grow above their basis size, so
underflow may occur if the container becomes larger than the line's
combined basis size.

[Upstream media: Diagram showing two items in a line with FlexMode set to Shrink.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/classes/UIListLayout/FlexMode-Shrink.png)

When the container's size is either larger or smaller than the flex line's
combined basis size, a value of [UIFlexMode.Fill](../enums/UIFlexMode.md) sets an effective
`1:1` grow‑shrink ratio on the parent [GuiObject](GuiObject.md). This setting
ensures the flex line always fills the container, even if the container
size changes.

[Upstream media: Diagram showing two items in a line with FlexMode set to Fill.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/classes/UIListLayout/FlexMode-Fill.png)

For fine-tuned layouts, a value of [UIFlexMode.Custom](../enums/UIFlexMode.md) enables the
[GrowRatio](UIFlexItem.md) and
[ShrinkRatio](UIFlexItem.md) properties, allowing for
relative growth or shrinking of the object in a ratio compared to other
flex objects also under control of a [UIFlexItem](UIFlexItem.md).


**Type:** UIFlexMode

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### UIFlexItem.GrowRatio

Determines the amount the parent [GuiObject](GuiObject.md) grows relative to other
items in the line. Applies only if [FlexMode](UIFlexItem.md) is
set to [UIFlexMode.Custom](../enums/UIFlexMode.md).


If there is free space in the flex line, this property determines the
amount the parent [GuiObject](GuiObject.md) grows relative to other flex items in
the line. Applies only if [FlexMode](UIFlexItem.md) is set to
[UIFlexMode.Custom](../enums/UIFlexMode.md).


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### UIFlexItem.ItemLineAlignment

Cross-axis alignment of the specific parent [GuiObject](GuiObject.md) within the
flex line.


Cross-axis alignment of the specific parent [GuiObject](GuiObject.md) within the
flex line. See [UIListLayout.ItemLineAlignment](UIListLayout.md) for details.


**Type:** ItemLineAlignment

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### UIFlexItem.ShrinkRatio

Determines the amount the parent [GuiObject](GuiObject.md) shrinks relative to
other items in the line. Applies only if
[FlexMode](UIFlexItem.md) is set to [UIFlexMode.Custom](../enums/UIFlexMode.md).


If there is overflow in the flex line, this property determines the amount
the parent [GuiObject](GuiObject.md) shrinks relative to other flex items in the
line. Applies only if [FlexMode](UIFlexItem.md) is set to
[UIFlexMode.Custom](../enums/UIFlexMode.md).


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20T-Z.md#uiflexitem) — 4 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
