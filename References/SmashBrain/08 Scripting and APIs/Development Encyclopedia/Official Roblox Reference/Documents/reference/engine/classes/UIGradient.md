---
title: UIGradient — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/UIGradient.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UIGradient.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# UIGradient

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UIGradient.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Applies a color and transparency gradient to the parent [GuiObject](GuiObject.md).


`UIGradient` applies a color and transparency gradient to the parent
[GuiObject](GuiObject.md). The appearance of the gradient is configurable through its
[Color](UIGradient.md), [Transparency](UIGradient.md),
[Offset](UIGradient.md), [Rotation](UIGradient.md),
[Scale](UIGradient.md), [TileMode](UIGradient.md), and
[Type](UIGradient.md).

`UIGradient` will not apply to child or descendant
[GuiObjects](GuiObject.md). In order to apply the same gradient to multiple
objects, you will need multiple gradient instances.

See also [appearance modifiers](../../../ui/appearance-modifiers.md#gradient)
for more information on the `UIGradient` modifier and how it works.

#### Supported Objects

You can apply `UIGradient` modifiers to [Frame](Frame.md), [TextLabel](TextLabel.md),
[TextButton](TextButton.md), [ImageLabel](ImageLabel.md), [ImageButton](ImageButton.md), [Path2D](Path2D.md),
and [ViewportFrame](ViewportFrame.md). However, [ScrollingFrame](ScrollingFrame.md) and [TextBox](TextBox.md)
are not currently supported.

#### Performance Considerations

In order to efficiently use a `UIGradient`, follow these principles:

- Avoid using more than 6 color stops on the [Color](UIGradient.md)
  sequence.

- Avoid using a `UIGradient` on any object that applies a text stroke
  ([TextStrokeColor3](https://create.roblox.com/docs/reference/engine/classes/TextLabel.md%29), as the gradient will
  try to blend with strokes and borders, and may cause performance issues.

- Avoid setting [Color](UIGradient.md) and
  [Transparency](UIGradient.md) frequently: this causes the
  sequence of colors to rebuild often, which is expensive. If possible, set
  these properties only once and try to animate the
  [Offset](UIGradient.md) or [Rotation](UIGradient.md)
  properties to achieve a similar effect. Alternatively, you can change the
  color of the parent [GuiObject](GuiObject.md) using such properties as
  [BackgroundColor3](GuiObject.md),
  [ImageColor3](ImageLabel.md), or
  [TextColor3](TextLabel.md).

- When applying an unchanging gradient on a UI element whose state changes a
  lot, there is a tradeoff between using a `UIGradient` (processing time) and
  a static gradient image (memory).


**Inherits:** [UIComponent](UIComponent.md)

**Memory Category:** Instances

## Properties

### UIGradient.Color

Determines the color blended with the parent [GuiObject](GuiObject.md) along the
length of the gradient.


This property describes the color to blend with the parent
[GuiObject](GuiObject.md) along the provided [ColorSequence](../datatypes/ColorSequence.md). This
property works in a similar manner to [Beam.Color](Beam.md) or
[Trail.Color](Trail.md), except that it applies over a distance determined by
the [Offset](UIGradient.md) and
[Rotation](UIGradient.md).


**Type:** ColorSequence

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### UIGradient.Enabled

Whether the gradient is enabled or not.


Whether the gradient is enabled or not.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### UIGradient.Offset

Determines the scalar translation of the gradient from the center of the
parent [GuiObject](GuiObject.md).


This property determines the scalar translation of the gradient from the
center of the parent [GuiObject](GuiObject.md). It is a scalar translation,
meaning that the actual pixel offset is determined by the
[AbsoluteSize](GuiBase2d.md) of the parent
[GuiObject](GuiObject.md). For example, a value of `(1, 0)` shifts the gradient
horizontally to the right by a distance equal to the parent object's size.
Depending on the [Rotation](UIGradient.md), this may cause the
gradient to be partially visible or not visible at all.

Also see [Rotation](UIGradient.md) which also affects the
geometry of the applied gradient.


**Type:** Vector2

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### UIGradient.Rotation

Determines the clockwise rotation in degrees of the gradient starting from
left to right.


This property determines the **clockwise** rotation in degrees of the
`UIGradient` starting from left to right. The beginning and end control
points snap to the edges of the parent [GuiObject](GuiObject.md), but maintain the
provided rotation.

Also see [Offset](UIGradient.md) which also affects the geometry
of the applied gradient.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### UIGradient.Scale

Multiplies the extent of the gradient, controlling how much of the
color/transparency sequence is visible within the element.


This property multiplies the extent of the gradient, controlling how much
of the color/transparency sequence is visible within the parent
[GuiObject](GuiObject.md).

- A value of `1` (default) means the full sequence spans the element
  exactly once.

- Values **less** than `1` compress the gradient so that the full sequence
  fits in a smaller region. The remaining area is determined by
  [TileMode](UIGradient.md). Note that `Scale` is clamped to a
  minimum of `0.001` to avoid degenerate gradients.

- Values **greater** than `1` stretch the gradient beyond the element
  bounds so that only a portion of the sequence is visible.

The effect of `Scale` also depends on the gradient's
[Type](UIGradient.md):

- [GradientType.Linear](../enums/GradientType.md) — `Scale` affects the distance between the
  start and end control points.

- [GradientType.Radial](../enums/GradientType.md) — `Scale` affects the radius of the radial
  gradient.

- [GradientType.Elliptical](../enums/GradientType.md) — `Scale` affects both radii of the
  elliptical gradient.

- [GradientType.Conical](../enums/GradientType.md) — `Scale` affects the angular sweep, clamped
  so that the sweep does not exceed a full revolution.

See also [TileMode](UIGradient.md) which determines how the
gradient repeats when `Scale` causes it to not fill the entire element.


**Type:** float

**Tags:** ["NotBrowsable"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### UIGradient.TileMode

Determines how the gradient repeats.


This property determines what happens when the gradient
[Scale](UIGradient.md) is less than `1` or when
[Offset](UIGradient.md) shifts the gradient so that it does not
fully cover the element. See [GradientTileMode](../enums/GradientTileMode.md) for possible values
and their effect.

See also [Scale](UIGradient.md) which controls how much of the
color/transparency sequence is visible.


**Type:** GradientTileMode

**Tags:** ["NotBrowsable"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### UIGradient.Transparency

Determines how much the parent [GuiObject](GuiObject.md) can be seen through along
the length of the gradient.


This property describes how opaque the parent UI element will be along the
provided [NumberSequence](../datatypes/NumberSequence.md). This property works in a similar
manner to [Beam.Transparency](Beam.md) or [Trail.Transparency](Trail.md), except
that it applies over a distance determined by the
[Offset](UIGradient.md) and [Rotation](UIGradient.md).

Note that the envelope values of the
[NumberSequenceKeypoints](../datatypes/NumberSequenceKeypoint.md) are ignored.


**Type:** NumberSequence

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### UIGradient.Type

Determines the shape of the gradient as linear, radial, elliptical, or
conical.


This property determines how the gradient varies across the parent
[GuiObject](GuiObject.md). See [GradientType](../enums/GradientType.md) for possible values and their
effect.

See also [Scale](UIGradient.md) which controls how much of the
color/transparency sequence is visible, and
[TileMode](UIGradient.md) which determines repetition behavior.


**Type:** GradientType

**Tags:** ["NotBrowsable"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20T-Z.md#uigradient) — 7 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
