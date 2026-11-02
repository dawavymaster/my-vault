---
title: UIShadow — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/UIShadow.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UIShadow.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# UIShadow

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UIShadow.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Renders configurable shape or text shadows for the parent UI instance.


`UIShadow` renders a shadow for its parent UI instance. Key features include:

- Adjust the shadow's blurriness with [BlurRadius](UIShadow.md).
- Adjust the shadow's color and transparency with [Color](UIShadow.md)
  and [Transparency](UIShadow.md).
- Adjust the shadow's position and size relative to the parent with
  [Offset](UIShadow.md) and [Spread](UIShadow.md).
- Add multiple shadows under the same parent and adjust their render order
  with [ZIndex](UIShadow.md).
- Add a shadow to the text in [TextLabel](TextLabel.md), [TextButton](TextButton.md), or
  [TextBox](TextBox.md) with [Mode](UIShadow.md).
- Add an inset shadow with [Inset](UIShadow.md).
- Hide the part of the shadow directly behind the parent with
  [ShowBehindParent](UIShadow.md).
- Apply a gradient to a shadow's color with a child [UIGradient](UIGradient.md).
- If the parent is rotated with [GuiObject.Rotation](GuiObject.md), the shadow will
  also be rotated.
- If the parent has round corners with [UICorner](UICorner.md), the shadow will also
  have round corners.

#### Limitations

- `UIShadow` does not support [Path2D](Path2D.md).
- You cannot apply textures to a `UIShadow`.


**Inherits:** [UIComponent](UIComponent.md)

**Memory Category:** Instances

## Properties

### UIShadow.BlurRadius

Determines the shadow's blurriness.


This property determines the shadow's blurriness. A larger value makes the
shadow's edges appear softer.

Note that the scale factor of this [UDim](../datatypes/UDim.md) property is relative to
the parent's width or height, whichever is shorter. This property must
also be non-negative; a negative value will be treated as `0`.


**Type:** UDim

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### UIShadow.Color

Determines the shadow's color.


This property determines the shadow's color.


**Type:** Color3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### UIShadow.Enabled

Determines whether the `UIShadow` is visible.


This property determines whether the `UIShadow` is visible. Default is
`true`.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### UIShadow.Inset

Determines whether the `UIShadow` is an inset shadow.


When `true`, the shadow appears on top of and inside the parent. When
`false`, the shadow appears behind the parent.

Defaults to `false`. This property has no effect when
[Mode](UIShadow.md) is [ApplyShadowMode.Text](../enums/ApplyShadowMode.md).


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### UIShadow.Mode

Determines whether the `UIShadow` applies to the parent's shape or text.


Determines whether the shadow applies to the parent's shape or text.
Defaults to [ApplyShadowMode.Shape](../enums/ApplyShadowMode.md), which renders a shadow for the
parent's rectangular area.

[ApplyShadowMode.Text](../enums/ApplyShadowMode.md) renders a shadow for text in a
[TextLabel](TextLabel.md), [TextButton](TextButton.md), or [TextBox](TextBox.md). On other
classes, text mode renders no shadow.

[Shape](../enums/ApplyShadowMode.md) mode and
[Text](../enums/ApplyShadowMode.md) mode shadows can coexist under the same
parent.

The following properties have no effect in text mode:

- [Spread](UIShadow.md)
- [Inset](UIShadow.md)
- [ShowBehindParent](UIShadow.md)


**Type:** ApplyShadowMode

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### UIShadow.Offset

Moves the shadow relative to the parent's position.


This property moves the shadow relative to the parent's position. The X
scale factor is relative to the parent's width, and the Y scale factor is
relative to the parent's height.


**Type:** UDim2

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### UIShadow.ShowBehindParent

Determines whether the shadow renders directly behind the parent.


When `true`, the entire shadow is rendered. When `false`, the parent's
shape masks the portion of the shadow directly behind it. Disabling this
property prevents a shadow from obscuring content behind a transparent
parent.

Defaults to `true`. This property has no effect when
[Mode](UIShadow.md) is [ApplyShadowMode.Text](../enums/ApplyShadowMode.md) or
[Inset](UIShadow.md) is `true`.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### UIShadow.Spread

Expands or shrinks the shadow relative to the parent's size.


This property expands or shrinks the shadow relative to the parent's size.
The X scale factor is relative to the parent's width, and the Y scale
factor is relative to the parent's height. Properties that are relative to
the parent's size, such as the scale factors of
[BlurRadius](UIShadow.md) and [Offset](UIShadow.md),
are not affected by `Spread`.

This property has no effect when [Mode](UIShadow.md) is
[ApplyShadowMode.Text](../enums/ApplyShadowMode.md).

When [Inset](UIShadow.md) is `true`, positive `Spread` values
expand the shadow toward the center of the parent instead of outward.


**Type:** UDim2

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### UIShadow.Transparency

Sets the shadow's transparency.


This property sets the shadow's transparency, with `0` being fully opaque
and `1` being fully transparent.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### UIShadow.ZIndex

Determines the shadow's render order relative to sibling `UIShadow`
instances.


If a UI instance has multiple shadows, they are rendered in order of
increasing `ZIndex`. Since all shadows are rendered below the parent
instance, `ZIndex` can only be negative.


**Type:** int

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20T-Z.md#uishadow) — 8 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
