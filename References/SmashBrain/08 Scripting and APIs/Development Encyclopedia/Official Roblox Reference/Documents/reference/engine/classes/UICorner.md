---
title: UICorner — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/UICorner.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UICorner.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# UICorner

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UICorner.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

UI modifier which applies deformation to corners of its parent
[GuiObject](GuiObject.md).


`UICorner` is a modifier which applies deformation to corners of its parent
[GuiObject](GuiObject.md). Input, but not descendants, will be clipped to the round
corner area. See
[UI appearance modifiers](../../../ui/appearance-modifiers.md#corners) for
examples.

In order to keep the circular shape of round corners, each corner radius
([UDim](https://create.roblox.com/docs/reference/engine/datatypes/UDim.md%29) is internally calculated as follows:

- The radius of the **X** axis is always the same as the radius of **Y** axis.
- [Scale](../datatypes/UDim.md) rounding will always apply to the **minimum**
  width or height.
- Rounded rectangles will always be in a "pill" shape if
  [CornerRadius](UICorner.md) is set to a value that leads to a
  calculated result greater than half of the rectangle's minimum width or
  height.

Alternatively to `UICorner`, rounded corners can be accomplished using
**slices** which are suitable for decorative borders that are not simply
rounded. See [9‑Slice Design](../../../ui/9-slice.md) for details.

Note that `UICorner` can not be applied to a [ScrollingFrame](ScrollingFrame.md).

#### Individual Corners

Each corner has its own radius property
([TopLeftRadius](UICorner.md),
[TopRightRadius](UICorner.md),
[BottomRightRadius](UICorner.md),
[BottomLeftRadius](https://create.roblox.com/docs/reference/engine/classes/UICorner.md%29). The
[CornerRadius](UICorner.md) property is a convenience shorthand
that sets all four corners at once and reads from
[TopLeftRadius](UICorner.md).

When using [styling](../../../ui/styling/index.md) with `UICorner`, avoid
configuring both [CornerRadius](UICorner.md) and the individual
corner radii in style rules at the same time, as this may produce unexpected
results.


**Inherits:** [UIComponent](UIComponent.md)

**Memory Category:** Instances

## Properties

### UICorner.BottomLeftRadius

Determines the radius of the bottom-left corner.


This property is currently in beta. To use it, enable **New UI
Capabilities** in Studio's beta features window.

A [UDim](../datatypes/UDim.md) property that determines the radius of the bottom-left
corner independently. Setting [CornerRadius](UICorner.md)
overwrites all four individual corner radii to the same value.


**Type:** UDim

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Individual Corners

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### UICorner.BottomRightRadius

Determines the radius of the bottom-right corner.


This property is currently in beta. To use it, enable **New UI
Capabilities** in Studio's beta features window.

A [UDim](../datatypes/UDim.md) property that determines the radius of the bottom-right
corner independently. Setting [CornerRadius](UICorner.md)
overwrites all four individual corner radii to the same value.


**Type:** UDim

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Individual Corners

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### UICorner.CornerRadius

Sets all four corner radii at once and reads from
[TopLeftRadius](UICorner.md).


A convenience [UDim](../datatypes/UDim.md) property that acts as a shorthand for the
four individual corner radius properties. Writing to this property sets
[TopLeftRadius](UICorner.md),
[TopRightRadius](UICorner.md),
[BottomRightRadius](UICorner.md), and
[BottomLeftRadius](UICorner.md) to the same value.
Reading this property returns the value of
[TopLeftRadius](UICorner.md).


**Type:** UDim

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["UI"]

### UICorner.TopLeftRadius

Determines the radius of the top-left corner.


This property is currently in beta. To use it, enable **New UI
Capabilities** in Studio's beta features window.

A [UDim](../datatypes/UDim.md) property that determines the radius of the top-left
corner independently. Setting [CornerRadius](UICorner.md)
overwrites all four individual corner radii to the same value.


**Type:** UDim

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Individual Corners

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### UICorner.TopRightRadius

Determines the radius of the top-right corner.


This property is currently in beta. To use it, enable **New UI
Capabilities** in Studio's beta features window.

A [UDim](../datatypes/UDim.md) property that determines the radius of the top-right
corner independently. Setting [CornerRadius](UICorner.md)
overwrites all four individual corner radii to the same value.


**Type:** UDim

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Individual Corners

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20T-Z.md#uicorner) — 5 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
