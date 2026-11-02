---
title: UIStroke — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/UIStroke.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UIStroke.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# UIStroke

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UIStroke.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Applies an outline to text or a UI border.


[UIStroke](UIStroke.md) applies an outline to text or a UI border. Some properties
may require enabling the
[Improved UIStrokes beta](https://devforum.roblox.com/t/studio-beta-uistroke-improvements-scaling-offsets-and-more/3958036).

Key features include:

- Adjust the [Color](UIStroke.md) and
  [Thickness](UIStroke.md) of the stroke outline.
- Change the stroke [Transparency](UIStroke.md) independently
  from the text or UI object.
- Choose the [LineJoinMode](UIStroke.md) of the stroke (round,
  bevel, or miter).
- Specify the [BorderStrokePosition](UIStroke.md) on
  its parent's border and/or an additional
  [BorderOffset](UIStroke.md) to the stroke's position.
- Add a gradient to the stroke via the [UIGradient](UIGradient.md) instance.
- Use [rich text](../../../ui/rich-text.md) tags to add stroke to inline text
  segments.

For more details on the [UIStroke](UIStroke.md) object, see
[Appearance Modifiers](../../../ui/appearance-modifiers.md).


**Inherits:** [UIComponent](UIComponent.md)

**Memory Category:** Instances

## Properties

### UIStroke.ApplyStrokeMode

Determines whether to apply the stroke to the object's border instead of
the text itself.


When a [UIStroke](UIStroke.md) instance is applied to a text object, this
property determines whether to apply the stroke to the object's border
instead of the text itself.



[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UIStroke-As-Text-Outline.png)

<code>ApplyStrokeMode</code> = <code>Enum.ApplyStrokeMode.Contextual|Contextual</code>





[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UIStroke-Stroke-Mode-Border.png)

<code>ApplyStrokeMode</code> = <code>Enum.ApplyStrokeMode.Border|Border</code>





**Type:** ApplyStrokeMode

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### UIStroke.BorderOffset

Specifies an additional offset to the stroke's position, relative to the
parent's minimum height or width.


This property specifies an additional offset ([UDim](https://create.roblox.com/docs/reference/engine/datatypes/UDim.md%29) to the
stroke's position, relative to the parent's minimum height or width.



[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UIStroke-BorderOffset-Out.png)

<code>BorderOffset</code> = <code>(0.15, 0)</code>





[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UIStroke-BorderOffset-In.png)

<code>BorderOffset</code> = <code>(0, -16)</code>





**Type:** UDim

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### UIStroke.BorderStrokePosition

Determines the stroke's position on its parent's border.


This property determines the stroke's position on its parent's border as
an [BorderStrokePosition](../enums/BorderStrokePosition.md) value.



[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UIStroke-BorderStrokePosition-Center.png)

<code>BorderStrokePosition</code> = <code>Enum.BorderStrokePosition.Center|Center</code>





[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UIStroke-BorderStrokePosition-Inner.png)

<code>BorderStrokePosition</code> = <code>Enum.BorderStrokePosition.Inner|Inner</code>





[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UIStroke-BorderStrokePosition-Outer.png)

<code>BorderStrokePosition</code> = <code>Enum.BorderStrokePosition.Outer|Outer</code>





**Type:** BorderStrokePosition

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### UIStroke.Color

Determines the stroke color.


Determines the [UIStroke](UIStroke.md) color. You can also insert a
[UIGradient](UIGradient.md) instance as a child to create gradient strokes.



[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UIStroke-Color-Solid.png)

<code>Color</code> = <code>(0, 95, 225)</code>





[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UIStroke-Color-Gradient.png)

<code>UIStroke</code> with <code>Class.UIGradient</code> child





**Type:** Color3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### UIStroke.Enabled

Determines whether the stroke in visible.


This property determines whether the [UIStroke](UIStroke.md) is visible. When set
to `false`, the stroke will not be rendered. Defaults to `true`.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### UIStroke.LineJoinMode

Determines how corners are interpreted.


This property determines how corners are interpreted. It accepts an
[LineJoinMode](../enums/LineJoinMode.md) value of either [Round](../enums/LineJoinMode.md)
(default), [Bevel](../enums/LineJoinMode.md), or
[Miter](../enums/LineJoinMode.md).



[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UIStroke-LineJoinMode-Round.png)

<code>LineJoinMode</code> = <code>Enum.LineJoinMode.Round|Round</code>





[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UIStroke-LineJoinMode-Bevel.png)

<code>LineJoinMode</code> = <code>Enum.LineJoinMode.Bevel|Bevel</code>





[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UIStroke-LineJoinMode-Miter.png)

<code>LineJoinMode</code> = <code>Enum.LineJoinMode.Miter|Miter</code>





**Type:** LineJoinMode

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### UIStroke.StrokeSizingMode

Determines whether the stroke's [Thickness](UIStroke.md) will
be measured in pixels or be relative to the parent.


This property determines whether the stroke's
[Thickness](UIStroke.md) will be measured in pixels or be
scaled relative to the parent. See [StrokeSizingMode](../enums/StrokeSizingMode.md) for further
details.


**Type:** StrokeSizingMode

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### UIStroke.Thickness

Determines the stroke's thickness.


This property determines the stroke's thickness, measured in pixels
(default) or scaled relative to the parent, depending on
[StrokeSizingMode](UIStroke.md).



[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UIStroke-Thickness-4.png)

<code>Thickness</code> = <code>4</code>





[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UIStroke-Thickness-12.png)

<code>Thickness</code> = <code>12</code>




Be mindful of [tweening](../../../ui/animation.md) this [UIStroke](UIStroke.md)
property when applied to text objects. This renders and stores many glyph
sizes each frame, potentially causing performance issues or text
flickering.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### UIStroke.Transparency

Sets the stroke opacity independently of the parent object's
[BackgroundTransparency](GuiObject.md) or
[TextTransparency](TextLabel.md).


This property sets the stroke opacity independently of the parent object's
[BackgroundTransparency](GuiObject.md) or
[TextTransparency](TextLabel.md). This allows you to
render text and borders that are "hollow" (consisting of only an outline).



[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UIStroke-Transparency-A.png)

<code>Transparency</code> = <code>0.5</code> &nbsp;&middot;&nbsp; <code>Class.TextLabel.TextTransparency</code> = <code>0</code>





[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UIStroke-Transparency-B.png)

<code>Transparency</code> = <code>0</code> &nbsp;&middot;&nbsp; <code>Class.TextLabel.TextTransparency</code> = <code>1</code>





**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### UIStroke.ZIndex

Determines the order in which the stroke renders relative to sibling
[UIStroke](UIStroke.md) instances.


This property determines the order in which the stroke renders relative to
sibling [UIStroke](UIStroke.md) instances. Those with a lower `ZIndex` render
under (behind) those with a higher `ZIndex`.

Note that the rendering order for [UIStroke](UIStroke.md) instances with the same
`ZIndex` is undefined. Do not apply multiple [UIStroke](UIStroke.md) instances
with the same `ZIndex` if their rendering order matters.


**Type:** int

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20T-Z.md#uistroke) — 10 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
