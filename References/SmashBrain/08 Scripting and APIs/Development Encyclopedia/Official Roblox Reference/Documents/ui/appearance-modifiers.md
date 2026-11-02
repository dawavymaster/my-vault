---
title: UI appearance modifiers — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: ui/appearance-modifiers.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/ui/appearance-modifiers.md
license: CC-BY-4.0 prose; MIT code samples
---

# UI appearance modifiers

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/ui/appearance-modifiers.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

import BetaAlert from '../includes/beta-features/beta-alert.md'

By utilizing **appearance modifiers**, you can further customize the appearance of your [GuiObjects](../reference/engine/classes/GuiObject.md).

- Apply a [gradient](#gradient) to the background of an object.
- Apply a [stroke](#stroke) to text or a border.
- Set [rounded corners](#corners) for an object.
- Increase [padding](#padding) between the borders of an object.
- Add a [drop shadow](#shadow) behind an object.

## Gradient

The [UIGradient](../reference/engine/classes/UIGradient.md) object applies a color and transparency gradient to its parent [GuiObject](../reference/engine/classes/GuiObject.md).



  

		[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UIGradient-Example.png)
	

	

		[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/explorer/UIGradient.png)
	




You can configure the gradient by:

- Setting its [colors](#color-sequence) through a [ColorSequence](../reference/engine/datatypes/ColorSequence.md) in the gradient's [Color](../reference/engine/classes/UIGradient.md) property.
- Setting its [transparency](#transparency) through a [NumberSequence](../reference/engine/datatypes/NumberSequence.md) in the gradient's [Transparency](../reference/engine/classes/UIGradient.md) property.
- Choosing the gradient's [type](#type) through the [Type](../reference/engine/classes/UIGradient.md) property.
- Choosing the gradient's [starting point](#offset-and-rotation) (inside or outside the parent's bounds) through the [Offset](../reference/engine/classes/UIGradient.md) property.
- Choosing the gradient's [angle](#offset-and-rotation) through the [Rotation](../reference/engine/classes/UIGradient.md) property.
- Choosing the gradient's [scale](#scale) through the [Scale](../reference/engine/classes/UIGradient.md) property.
- Choosing the gradient's [edge sampling](#tile-mode) behavior through the [TileMode](../reference/engine/classes/UIGradient.md) property.

### Color sequence

To set a gradient's color sequence:

1. In the [Explorer](../studio/explorer.md) window, select the [UIGradient](../reference/engine/classes/UIGradient.md).
1. In the [Properties](../studio/properties.md) window, click inside the [Color](../reference/engine/classes/UIGradient.md) property field, then click the **&ctdot;** button to the right of the input box.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/properties/UIGradient-Open-ColorSequence-Window.png)

1. Each triangle on the bottom axis of the color sequence is a **keypoint** that determines the color value at that point.

   [Upstream media: Color sequence popup from white to white](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/general/ColorSequence-White-Keypoints-Labeled.png)
   1. Click a keypoint in the color sequence to select or reposition it, or add another keypoint by clicking anywhere on the graph.
   2. Click the small square next to **Color** to open the **Colors** pop-up window, then select the desired color for the keypoint.
   3. If needed, repeat these steps to add/adjust colors across the graph.

### Transparency

To adjust a gradient's transparency across its range:

1. In the [Explorer](../studio/explorer.md) window, select the [UIGradient](../reference/engine/classes/UIGradient.md).
1. In the [Properties](../studio/properties.md) window, click inside the [Transparency](../reference/engine/classes/UIGradient.md) property field, then click the **&ctdot;** button to the right of the input box.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/properties/UIGradient-Open-NumberSequence-Window.png)

1. Each square across the number sequence graph is a **keypoint** that determines the transparency value at that point.

   [Upstream media: Keypoints labeled in number sequence popup](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/general/NumberSequence-0-0-Keypoints-Labeled.png)
   1. Click a keypoint in the number sequence to select or reposition it, or add another keypoint by clicking anywhere on the graph.
   2. Enter a specific time/value combination through the **Time** and **Value** inputs.
   3. If needed, repeat these steps to add/adjust transparency levels across the graph.

### Type

<BetaAlert betaName="Upgraded UIGradients" leadIn="This gradient feature is currently in beta. Enable it through " leadOut="." components={props.components} />

A gradient's [Type](../reference/engine/classes/UIGradient.md) property sets its type from among [Linear](../reference/engine/enums/GradientType.md), [Radial](../reference/engine/enums/GradientType.md), [Elliptical](../reference/engine/enums/GradientType.md), or [Conical](../reference/engine/enums/GradientType.md).

- [Linear](../reference/engine/enums/GradientType.md) — The color/transparency sequence transitions in a straight line across the element. The direction is controlled by its [rotation](#offset-and-rotation) and the position by its [offset](#offset-and-rotation). This is the default.

- [Radial](../reference/engine/enums/GradientType.md) — The color/transparency sequence radiates outward from the element's center, optionally shifted by [Offset](../reference/engine/classes/UIGradient.md). The radius is defined by the average of the element's width and height divided by two, effectively $\text{(width+height)/4}$. [Rotation](../reference/engine/classes/UIGradient.md) has no effect on a radial gradient.

- [Elliptical](../reference/engine/enums/GradientType.md) — The color/transparency sequence radiates outward from the element's center in an ellipse, optionally shifted by [Offset](../reference/engine/classes/UIGradient.md). The ellipse's horizontal and vertical radii are half the element's width and height, so the ellipse fits the element's bounds. [Rotation](../reference/engine/classes/UIGradient.md) rotates the ellipse's axes.

- [Conical](../reference/engine/enums/GradientType.md) — The color/transparency sequence sweeps clockwise around the center of the element, optionally shifted by [Offset](../reference/engine/classes/UIGradient.md). [Rotation](../reference/engine/classes/UIGradient.md) controls the starting and ending angle of the sweep. By default this sweeps from `0` to `360` degrees, but [Scale](../reference/engine/classes/UIGradient.md) values less than `1` can reduce that angle.







[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UIGradient-Type-Linear.png)

[Type](../reference/engine/classes/UIGradient.md) = [Linear](../reference/engine/enums/GradientType.md)









[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UIGradient-Type-Radial.png)

[Type](../reference/engine/classes/UIGradient.md) = [Radial](../reference/engine/enums/GradientType.md)









[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UIGradient-Type-Elliptical.png)

[Type](../reference/engine/classes/UIGradient.md) = [Elliptical](../reference/engine/enums/GradientType.md)









[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UIGradient-Type-Conical.png)

[Type](../reference/engine/classes/UIGradient.md) = [Conical](../reference/engine/enums/GradientType.md)








### Offset and rotation

The [Offset](../reference/engine/classes/UIGradient.md) and [Rotation](../reference/engine/classes/UIGradient.md) properties let you adjust the gradient's control points and its angle. As illustrated in the following diagrams, [Offset](../reference/engine/classes/UIGradient.md) is based on a **percentage** of the parent's width or height, and both positive or negative values are valid.





	

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UIGradient-Offset-X-0.png)
    
[Offset.X](../reference/engine/classes/UIGradient.md) = `0`

  





	

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UIGradient-Offset-X-Pos-0.25.png)
    
[Offset.X](../reference/engine/classes/UIGradient.md) = `0.25`

  





	

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UIGradient-Offset-X-Neg-0.25.png)
    
[Offset.X](../reference/engine/classes/UIGradient.md) = `-0.25`

  






Similarly, when you rotate the gradient, the control points also rotate:





  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UIGradient-Rotation-0.png)
    
[Rotation](../reference/engine/classes/UIGradient.md) = `0`

  





  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UIGradient-Rotation-Pos-45.png)
    
[Rotation](../reference/engine/classes/UIGradient.md) = `45`

  





  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UIGradient-Rotation-Neg-90.png)
    
[Rotation](../reference/engine/classes/UIGradient.md) = `-90`

  






### Scale

<BetaAlert betaName="Upgraded UIGradients" leadIn="This gradient feature is currently in beta. Enable it through " leadOut="." components={props.components} />

A gradient's [Scale](../reference/engine/classes/UIGradient.md) multiplies the extent of the gradient, controlling how much of the color/transparency sequence is visible within the element.

- When [Scale](../reference/engine/classes/UIGradient.md) is less than `1`, the gradient spans less than the full extent. The remaining color/transparency is filled in according to the [TileMode](../reference/engine/classes/UIGradient.md) property.

- When [Scale](../reference/engine/classes/UIGradient.md) is greater than `1`, the gradient spans more than the full extent and only a part of the color/transparency is visible.

- For [Elliptical](../reference/engine/enums/GradientType.md) gradients, [Scale](../reference/engine/classes/UIGradient.md) affects both radii of the ellipse.





  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UIGradient-Scale-1.0.png)
    
[Scale](../reference/engine/classes/UIGradient.md) = `1`

  





  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UIGradient-Scale-0.25.png)
    
[Scale](../reference/engine/classes/UIGradient.md) = `0.25`

  





  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UIGradient-Scale-1.8.png)
    
[Scale](../reference/engine/classes/UIGradient.md) = `1.8`

  






### Tile Mode

<BetaAlert betaName="Upgraded UIGradients" leadIn="This gradient feature is currently in beta. Enable it through " leadOut="." components={props.components} />

The [TileMode](../reference/engine/classes/UIGradient.md) property sets how the gradient repeats when the full sequence does not fully cover the parent element.

- [Clamp](../reference/engine/enums/GradientTileMode.md) — Default mode where the color/transparency values at the start and end of the sequence extend infinitely, so the start values fill any area before the gradient and the end values fill any area after it.

- [Repeat](../reference/engine/enums/GradientTileMode.md) — The gradient repeats by wrapping the color/transparency sequence tiles seamlessly from end back to start. This can produce a visible seam if the first and last color/transparency values in the sequence differ.

- [Mirror](../reference/engine/enums/GradientTileMode.md) — The gradient reflects at each boundary so the color/transparency sequence ping‑pongs. This produces a smooth repetition with no seam, since the direction reverses at each tile edge.





  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UIGradient-TileMode-Clamp.png)
    
[TileMode](../reference/engine/classes/UIGradient.md) = [Clamp](../reference/engine/enums/GradientTileMode.md)

  





  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UIGradient-TileMode-Repeat.png)
    
[TileMode](../reference/engine/classes/UIGradient.md) = [Repeat](../reference/engine/enums/GradientTileMode.md)

  





  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UIGradient-TileMode-Mirror.png)
    
[TileMode](../reference/engine/classes/UIGradient.md) = [Mirror](../reference/engine/enums/GradientTileMode.md)

  






## Stroke

The [UIStroke](../reference/engine/classes/UIStroke.md) instance applies an outline to text or a border. Key features include:

- Adjustable [color](#color-or-gradient) and [thickness](#thickness) of the stroke outline.
- Ability to set the stroke [transparency](#transparency-1) independently of the parent's transparency.
- Customizable [position and/or offset](#border-positionoffset) relative to the parent's border.
- Three [corner styles](#corner-style) (round, bevel, or miter).
- Stroke [gradient](#color-or-gradient) support through the [UIGradient](../reference/engine/classes/UIGradient.md) instance.

### Thickness

You can set the stroke width through the [Thickness](../reference/engine/classes/UIStroke.md) property which is measured in pixels (default) or scaled relative to the parent, depending on the modifier's [StrokeSizingMode](../reference/engine/classes/UIStroke.md). If stroke is on text and [StrokeSizingMode](../reference/engine/classes/UIStroke.md) is set to [ScaledSize](../reference/engine/enums/StrokeSizingMode.md), thickness is relative to the font size.

<GridContainer numColumns="2">
  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UIStroke-Thickness-4.png)
    
[UIStroke.Thickness](../reference/engine/classes/UIStroke.md) = `4`

  

  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UIStroke-Thickness-12.png)
    
[UIStroke.Thickness](../reference/engine/classes/UIStroke.md) = `12`

  

</GridContainer>



Avoid [tweening](animation.md) the [Thickness](../reference/engine/classes/UIStroke.md) property of a [UIStroke](../reference/engine/classes/UIStroke.md) instance applied to **text** objects. This renders and stores many glyph sizes each frame, potentially causing performance issues or text flickering.



### Color or gradient

You can set the stroke color through the [Color](../reference/engine/classes/UIStroke.md) property, as well as insert a child [UIGradient](../reference/engine/classes/UIGradient.md) instance to create gradient strokes.

<GridContainer numColumns="2">
  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UIStroke-Color-Solid.png)
    
[UIStroke.Color](../reference/engine/classes/UIStroke.md) = `(0, 95, 225)`

  

  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UIStroke-Color-Gradient.png)
    
[UIStroke](../reference/engine/classes/UIStroke.md) with [UIGradient](../reference/engine/classes/UIGradient.md) child

  

</GridContainer>



Both the parent object and [UIStroke](../reference/engine/classes/UIStroke.md) can have child [UIGradient](../reference/engine/classes/UIGradient.md) instances, letting you set gradients on the **stroke** and **fill** independently.



### Text outline or border

Depending on its parent type, [UIStroke](../reference/engine/classes/UIStroke.md) operates as either a **text outline** or as a **border**. When you parent [UIStroke](../reference/engine/classes/UIStroke.md) to a text object like [TextLabel](../reference/engine/classes/TextLabel.md), it applies to the text's outline; when you parent [UIStroke](../reference/engine/classes/UIStroke.md) to other [GuiObjects](../reference/engine/classes/GuiObject.md), it applies to the border.

<GridContainer numColumns="2">
  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UIStroke-As-Text-Outline.png)
    
[TextLabel](../reference/engine/classes/TextLabel.md) with [UIStroke](../reference/engine/classes/UIStroke.md) child

  

  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UIStroke-As-Border.png)
    
[Frame](../reference/engine/classes/Frame.md) with [UIStroke](../reference/engine/classes/UIStroke.md) and [UICorner](../reference/engine/classes/UICorner.md) children

  

</GridContainer>

When applied to a text object, you can override the default stroke behavior by the [ApplyStrokeMode](../reference/engine/classes/UIStroke.md) property, letting you apply the stroke to the object's bounds instead of the text itself. You can even control the text outline and border independently by parenting two [UIStroke](../reference/engine/classes/UIStroke.md) instances to a text object, one set to **Contextual** and the other to **Border**.

<GridContainer numColumns="2">
  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UIStroke-As-Text-Outline.png)
    
[UIStroke.ApplyStrokeMode](../reference/engine/classes/UIStroke.md) = [Contextual](../reference/engine/enums/ApplyStrokeMode.md)

  

  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UIStroke-Stroke-Mode-Border.png)
    
[UIStroke.ApplyStrokeMode](../reference/engine/classes/UIStroke.md) = [Border](../reference/engine/enums/ApplyStrokeMode.md)

  

</GridContainer>

### Border position/offset

[BorderStrokePosition](../reference/engine/classes/UIStroke.md) sets the stroke's position relative to its parent's border and [BorderOffset](../reference/engine/classes/UIStroke.md) lets you specify an additional offset to the stroke's position.

<GridContainer numColumns="3">
	

	[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UIStroke-BorderStrokePosition-Center.png)
	
[BorderStrokePosition](../reference/engine/classes/UIStroke.md) = [Center](../reference/engine/enums/BorderStrokePosition.md)

	

	

	[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UIStroke-BorderStrokePosition-Inner.png)
	
[BorderStrokePosition](../reference/engine/classes/UIStroke.md) = [Inner](../reference/engine/enums/BorderStrokePosition.md)

	

	

	[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UIStroke-BorderStrokePosition-Outer.png)
	
[BorderStrokePosition](../reference/engine/classes/UIStroke.md) = [Outer](../reference/engine/enums/BorderStrokePosition.md)

	

</GridContainer>

<GridContainer numColumns="3">
	

	[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UIStroke-BorderOffset-Out.png)
	
[BorderOffset](../reference/engine/classes/UIStroke.md) = `(0.15, 0)`

	

	

	[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UIStroke-BorderOffset-In.png)
	
[BorderOffset](../reference/engine/classes/UIStroke.md) = `(0, -16)`

	

</GridContainer>

### Transparency

The [Transparency](../reference/engine/classes/UIStroke.md) property sets the stroke transparency independently of the parent object's [BackgroundTransparency](../reference/engine/classes/GuiObject.md) or [TextTransparency](../reference/engine/classes/TextLabel.md). This allows you to render text and borders that are "hollow" (consisting of only an outline).

<GridContainer numColumns="2">
  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UIStroke-Transparency-A.png)
    
[TextLabel.TextTransparency](../reference/engine/classes/TextLabel.md) = `0`
[UIStroke.Transparency](../reference/engine/classes/UIStroke.md) = `0.5`

  

  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UIStroke-Transparency-B.png)
    
[TextLabel.TextTransparency](../reference/engine/classes/TextLabel.md) = `1`
[UIStroke.Transparency](../reference/engine/classes/UIStroke.md) = `0`

  

</GridContainer>

### Corner style

The [LineJoinMode](../reference/engine/classes/UIStroke.md) property lets you control how corners are interpreted. It accepts a value of either [Round](../reference/engine/enums/LineJoinMode.md), [Bevel](../reference/engine/enums/LineJoinMode.md), or [Miter](../reference/engine/enums/LineJoinMode.md).

<GridContainer numColumns="3">
  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UIStroke-LineJoinMode-Round.png)
    
[LineJoinMode](../reference/engine/classes/UIStroke.md) = [Round](../reference/engine/enums/LineJoinMode.md)

  

  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UIStroke-LineJoinMode-Bevel.png)
    
[LineJoinMode](../reference/engine/classes/UIStroke.md) = [Bevel](../reference/engine/enums/LineJoinMode.md)

  

  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UIStroke-LineJoinMode-Miter.png)
    
[LineJoinMode](../reference/engine/classes/UIStroke.md) = [Miter](../reference/engine/enums/LineJoinMode.md)

  

</GridContainer>

### Layering

To layer multiple sibling [UIStroke](../reference/engine/classes/UIStroke.md) instances on a [GuiObject](../reference/engine/classes/GuiObject.md) from front to back, you can utilize the [ZIndex](../reference/engine/classes/UIStroke.md) property. Those with a lower [ZIndex](../reference/engine/classes/UIStroke.md) render under (behind) those with a higher [ZIndex](../reference/engine/classes/UIStroke.md).

Note that the rendering order for [UIStroke](../reference/engine/classes/UIStroke.md) instances with the same [ZIndex](../reference/engine/classes/UIStroke.md) is undefined. Do not apply multiple [UIStroke](../reference/engine/classes/UIStroke.md) instances with the same index if their rendering order matters.

## Corners

The [UICorner](../reference/engine/classes/UICorner.md) instance applies deformation to the corners of its parent [GuiObject](../reference/engine/classes/GuiObject.md). You can control the applied radius through the [CornerRadius](../reference/engine/classes/UICorner.md) property using either [Scale](../reference/engine/datatypes/UDim.md) or [Offset](../reference/engine/datatypes/UDim.md).

[Scale](../reference/engine/datatypes/UDim.md) rounds the corners to a **percentage** based on the total length of the **shortest** edge of the parent, meaning that a scale of `0.5` or higher deforms the parent into a "pill" shape, regardless of its width or height. [Offset](../reference/engine/datatypes/UDim.md) rounds the corners to a specific number of **pixels**, regardless of the width/height of the parent.





	

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UICorner-Scale-0.25.png)
    
[Scale](../reference/engine/datatypes/UDim.md) = `0.25` &nbsp;&middot;&nbsp; [Offset](../reference/engine/datatypes/UDim.md) = `0`

  





	

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UICorner-Scale-0.5.png)
    
[Scale](../reference/engine/datatypes/UDim.md) = `0.5` &nbsp;&middot;&nbsp; [Offset](../reference/engine/datatypes/UDim.md) = `0`

  





	

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UICorner-Offset-32.png)
    <center>
[Scale](../reference/engine/datatypes/UDim.md) = `0` &nbsp;&middot;&nbsp; [Offset](../reference/engine/datatypes/UDim.md) = `32`
</center>
  





	

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UICorner-Offset-64.png)
    <center>
[Scale](../reference/engine/datatypes/UDim.md) = `0` &nbsp;&middot;&nbsp; [Offset](../reference/engine/datatypes/UDim.md) = `64`
</center>
  






You can also control **individual corners** through the [TopLeftRadius](../reference/engine/classes/UICorner.md), [TopRightRadius](../reference/engine/classes/UICorner.md), [BottomRightRadius](../reference/engine/classes/UICorner.md), and [BottomLeftRadius](../reference/engine/classes/UICorner.md) properties.



	[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UICorner-Mixed-1.png)
	
[TopLeftRadius](../reference/engine/classes/UICorner.md) = `(0, 0)`
[TopRightRadius](../reference/engine/classes/UICorner.md) = `(0, 48)`
[BottomRightRadius](../reference/engine/classes/UICorner.md) = `(0, 48)`
[BottomLeftRadius](../reference/engine/classes/UICorner.md) = `(0, 0)`




## Padding

A [UIPadding](../reference/engine/classes/UIPadding.md) object applies top, bottom, left, and/or right padding to the contents of the parent [GuiObject](../reference/engine/classes/GuiObject.md). For example, you can move the text inside a text label downward or upward by applying an offset to the modifier's [PaddingBottom](../reference/engine/classes/UIPadding.md) property.

<GridContainer numColumns="3">
  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UIPadding-PaddingBottom-Default.png)
    
[TextLabel](../reference/engine/classes/TextLabel.md) without [UIPadding](../reference/engine/classes/UIPadding.md)

  

  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UIPadding-PaddingBottom-Offset-Negative.png)
    
[PaddingBottom](../reference/engine/classes/UIPadding.md) = `(0, -20)`

  

  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UIPadding-PaddingBottom-Offset-Positive.png)
    
[PaddingBottom](../reference/engine/classes/UIPadding.md) = `(0, 30)`

  

</GridContainer>

## Shadow

A [UIShadow](../reference/engine/classes/UIShadow.md) object renders a shadow for its parent UI instance. A shadow can follow the parent's rectangular shape or the glyphs of a text object. Shape shadows can appear outside or inside the parent, and mask the area directly behind the parent. Both shape and text shadows can use a color gradient.

If the parent has a [UICorner](../reference/engine/classes/UICorner.md) or a nonzero [GuiObject.Rotation](../reference/engine/classes/GuiObject.md), its shape shadow follows the same corners or rotation. [UIShadow](../reference/engine/classes/UIShadow.md) doesn't support [Path2D](../reference/engine/classes/Path2D.md) or textures.

<BetaAlert betaName="Upgraded UIShadows" leadIn="Some features are currently in beta. Enable them through " leadOut="." components={props.components} />

### Shape and text shadows

The [Mode](../reference/engine/classes/UIShadow.md) property determines what casts the shadow, and both modes can coexist under the same parent.

- [Shape](../reference/engine/enums/ApplyShadowMode.md) is the default. The shadow follows the rectangular area of any [GuiObject](../reference/engine/classes/GuiObject.md).
- [Text](../reference/engine/enums/ApplyShadowMode.md) follows the text glyphs of a [TextLabel](../reference/engine/classes/TextLabel.md), [TextButton](../reference/engine/classes/TextButton.md), or [TextBox](../reference/engine/classes/TextBox.md). Other UI objects don't render a shadow in this mode.

<GridContainer numColumns="2">
	

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UIShadow-Mode-Shape.png)
    
[Mode](../reference/engine/classes/UIShadow.md) = [Shape](../reference/engine/enums/ApplyShadowMode.md)

  

	

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UIShadow-Mode-Text.png)
    
[Mode](../reference/engine/classes/UIShadow.md) = [Text](../reference/engine/enums/ApplyShadowMode.md)

  

</GridContainer>

[Spread](../reference/engine/classes/UIShadow.md), [Inset](../reference/engine/classes/UIShadow.md), and [ShowBehindParent](../reference/engine/classes/UIShadow.md) have no effect in text mode.

### Blur

The [BlurRadius](../reference/engine/classes/UIShadow.md) property determines the shadow's blurriness. A larger value makes the shadow's edges appear softer. Note that the **scale** factor of this [UDim](../reference/engine/datatypes/UDim.md) property is relative to the parent's width or height, whichever is shorter.

<GridContainer numColumns="2">
	

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UIShadow-BlurRadius-Scale-0.png)
    
[BlurRadius](../reference/engine/classes/UIShadow.md) = `(0, 0)`

  

	

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UIShadow-BlurRadius-Scale-0.75.png)
    
[BlurRadius](../reference/engine/classes/UIShadow.md) = `(0.75, 0)`

  

</GridContainer>

### Color and transparency

The [Color](../reference/engine/classes/UIShadow.md) property determines the shadow's color, while [Transparency](../reference/engine/classes/UIShadow.md) sets the shadow's transparency with `0` being fully opaque and `1` being fully transparent.

<GridContainer numColumns="2">
	

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UIShadow-Color-White-Transparency-0.6.png)
    
[Color](../reference/engine/classes/UIShadow.md) = `(255, 255, 255)` &nbsp;&middot;&nbsp; [Transparency](../reference/engine/classes/UIShadow.md)&nbsp;=&nbsp;`0.6`

  

	

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UIShadow-Color-Maroon-Transparency-0.png)
    
[Color](../reference/engine/classes/UIShadow.md) = `(50, 0, 35)` &nbsp;&middot;&nbsp; [Transparency](../reference/engine/classes/UIShadow.md)&nbsp;=&nbsp;`0`

  

</GridContainer>

For a multicolor shadow, insert a [UIGradient](../reference/engine/classes/UIGradient.md) as a child of the [UIShadow](../reference/engine/classes/UIShadow.md). The gradient affects the shadow without changing the parent's fill.



  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UIShadow-Color-Gradient.png)
  
A [UIGradient](../reference/engine/classes/UIGradient.md) applies a cyan-to-purple gradient to the shape shadow.




### Offset and spread

The [Offset](../reference/engine/classes/UIShadow.md) property moves the shadow relative to the parent's position, while [Spread](../reference/engine/classes/UIShadow.md) expands or shrinks the shadow relative to the parent's size.

<GridContainer numColumns="2">
	

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UIShadow-Offset-Offset.png)
    
[Offset](../reference/engine/classes/UIShadow.md) = `{0, -14}, {0, 6}`

  

	

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UIShadow-Offset-Scale.png)
    
[Offset](../reference/engine/classes/UIShadow.md) = `{0.1, 0}, {-0.15, 0}`

  

	

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UIShadow-Spread-Offset.png)
    
[Spread](../reference/engine/classes/UIShadow.md) = `{0, 10}, {0, 10}`

  

	

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UIShadow-Spread-Scale.png)
    
[Spread](../reference/engine/classes/UIShadow.md) = `{0.3, 0}, {0.3, 0}`

  

</GridContainer>

### Inset shadows

Set [Inset](../reference/engine/classes/UIShadow.md) to `true` to render the shadow on top of and inside the parent instead of behind it. Positive [Spread](../reference/engine/classes/UIShadow.md) values expand an inset shadow toward the center of the parent.

<GridContainer numColumns="2">
	

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UIShadow-Inset-False.png)
    
[Inset](../reference/engine/classes/UIShadow.md) = `false`

  

	

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UIShadow-Inset-True.png)
    
[Inset](../reference/engine/classes/UIShadow.md) = `true`

  

</GridContainer>

### Reveal content behind a transparent parent

By default, [ShowBehindParent](../reference/engine/classes/UIShadow.md) is `true`, so the entire shape shadow renders, including the portion directly behind the parent. Set it to `false` to mask that portion of the shadow. This prevents the shadow from darkening content visible through a transparent parent.

<GridContainer numColumns="2">
	

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UIShadow-ShowBehindParent-True.png)
    
[ShowBehindParent](../reference/engine/classes/UIShadow.md) = `true`

  

	

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UIShadow-ShowBehindParent-False.png)
    
[ShowBehindParent](../reference/engine/classes/UIShadow.md) = `false`

  

</GridContainer>

This property has no effect on inset or text shadows.

### Layer shadows

Add multiple [UIShadow](../reference/engine/classes/UIShadow.md) instances to the same parent to combine effects. The [ZIndex](../reference/engine/classes/UIShadow.md) property controls their render order. Shadows with lower values render behind shadows with higher values.

The render order of shadows that share the same [ZIndex](../reference/engine/classes/UIShadow.md) is undefined. Assign each sibling shadow a different value when their order matters.

Related: [Subject index](../../Indexes/ui.md) · [Reference home](../../INDEX.md)
