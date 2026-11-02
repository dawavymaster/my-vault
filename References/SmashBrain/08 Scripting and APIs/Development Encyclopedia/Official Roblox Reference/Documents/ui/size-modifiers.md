---
title: Size modifiers and constraints — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: ui/size-modifiers.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/ui/size-modifiers.md
license: CC-BY-4.0 prose; MIT code samples
---

# Size modifiers and constraints

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/ui/size-modifiers.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

Alongside basic [sizing](position-and-size.md) of UI objects, you can utilize size modifiers to [scale](#scale) an object proportionally or [automatically resize](#automatic-sizing) it. You can also insert [size constraints](#constraints) to control **aspect ratio**, or set a minimum and maximum **size** or **text size**.

## Scale

A [UIScale](../reference/engine/classes/UIScale.md) object stores a numerical value that multiplies the [AbsoluteSize](../reference/engine/classes/GuiBase2d.md) property of the parent [GuiObject](../reference/engine/classes/GuiObject.md). For example, if you want an object to be twice as large as it currently is, you can insert a [UIScale](../reference/engine/classes/UIScale.md) object with a [Scale](../reference/engine/classes/UIScale.md) property of `2`.

This modifier is useful for "zooming in" while designing a detailed user interface in Studio, since it proportionally scales the object and all of its children, including any applied [appearance modifiers](appearance-modifiers.md) like [UIStroke](../reference/engine/classes/UIStroke.md) or [UICorner](../reference/engine/classes/UICorner.md). It's also useful to [tween](animation.md) the size of an object, for example to slightly increase the size of a button when a player hovers their mouse over it.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UIScale-Example.png)

## Automatic sizing

The [AutomaticSize](../reference/engine/classes/GuiObject.md) property automatically resizes a parent [GuiObject](../reference/engine/classes/GuiObject.md) to the size of its descendants. You can use this property in a variety of cases, including:

- Expanding a [GuiObject](../reference/engine/classes/GuiObject.md) to fit text that has been [localized](../production/localization/index.md) in many languages.
- Allowing users to [input text](text-input.md) within a [TextBox](../reference/engine/classes/TextBox.md), automatically adjusting its size based on the amount of text entered.
- Automatically adjusting the size of text objects using [rich text markup](rich-text.md), including font type and size.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/automatic-sizing/Intro-Frame.mp4)


You can enable the [AutomaticSize](../reference/engine/classes/GuiObject.md) property for any [GuiObject](../reference/engine/classes/GuiObject.md). By default, it is set to [None](../reference/engine/enums/AutomaticSize.md), but you can change its value to have specific control over which direction(s) the [GuiObject](../reference/engine/classes/GuiObject.md) resizes to fit its content.



[ScrollingFrame](../reference/engine/classes/ScrollingFrame.md) uses the [AutomaticCanvasSize](../reference/engine/classes/ScrollingFrame.md) property instead of [AutomaticSize](../reference/engine/classes/GuiObject.md). It behaves the same but resizes the frame's [CanvasSize](../reference/engine/classes/ScrollingFrame.md), not its base [Size](../reference/engine/classes/GuiObject.md).



To enable automatic sizing:

1. In the [Explorer](../studio/explorer.md) window, click any [GuiObject](../reference/engine/classes/GuiObject.md), such as a [Frame](../reference/engine/classes/Frame.md), [TextBox](../reference/engine/classes/TextBox.md), or [ImageLabel](../reference/engine/classes/ImageLabel.md).
2. In the [Properties](../studio/properties.md) window, navigate to the [AutomaticSize](../reference/engine/classes/GuiObject.md) property ([AutomaticCanvasSize](../reference/engine/classes/ScrollingFrame.md) for [ScrollingFrame](https://create.roblox.com/docs/reference/engine/classes/ScrollingFrame.md%29) and set it to one of the following options:

   - [X](../reference/engine/enums/AutomaticSize.md) &mdash; Resizes content horizontally.
   - [Y](../reference/engine/enums/AutomaticSize.md) &mdash; Resizes content vertically.
   - [XY](../reference/engine/enums/AutomaticSize.md) &mdash; Resizes content both horizontally and vertically.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/properties/GuiObject-AutomaticSize.png)

Once automatic sizing is set, note that other object properties behave as follows:





### AnchorPoint


Similar to the concept of [sizing](position-and-size.md#size) an object, [AutomaticSize](../reference/engine/classes/GuiObject.md) takes the [AnchorPoint](../reference/engine/classes/GuiObject.md) property into consideration when resizing content. For example, the following video displays three [TextLabels](../reference/engine/classes/TextLabel.md) that automatically resize from their anchor point.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/automatic-sizing/customizing-anchorpoint.mp4)


- The top label has an [AnchorPoint](../reference/engine/classes/GuiObject.md) value of [(0, 0.5)](../reference/engine/datatypes/Vector2.md) which anchors it to the middle of the left side.
- The middle label has an [AnchorPoint](../reference/engine/classes/GuiObject.md) value of [(0.5, 0.5)](../reference/engine/datatypes/Vector2.md) which anchors it to the center.
- The bottom label has an [AnchorPoint](../reference/engine/classes/GuiObject.md) value of [(1, 0.5)](../reference/engine/datatypes/Vector2.md) which anchors it to the middle of the right side.





### Size


When you enable [AutomaticSize](../reference/engine/classes/GuiObject.md), the object's [Size](../reference/engine/classes/GuiObject.md) property controls its **minimum size**. This means that the [GuiObject](../reference/engine/classes/GuiObject.md) cannot resize smaller than its core size along any axis.

For example, the following white [Frame](../reference/engine/classes/Frame.md) has a [Size](../reference/engine/classes/GuiObject.md) of `0` for both axes, meaning it doesn't have a minimum width/height and can resize according to its child objects.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/automatic-sizing/customizing-size-0.mp4)


In comparison, the following white [Frame](../reference/engine/classes/Frame.md) has a [Size.X](../reference/engine/classes/GuiObject.md) of `100`, so it cannot resize to a width less than 100 pixels.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/automatic-sizing/customizing-size-100.mp4)






### TextWrapped


When you enable **text wrapping** for a UI text object ([TextLabel](../reference/engine/classes/TextLabel.md), [TextButton](../reference/engine/classes/TextButton.md), or [TextBox](https://create.roblox.com/docs/reference/engine/classes/TextBox.md%29) and set the [AutomaticSize](../reference/engine/classes/GuiObject.md) property to either [Y](../reference/engine/enums/AutomaticSize.md) or [XY](../reference/engine/enums/AutomaticSize.md), the label resizes to accommodate any text that wraps across multiple lines. For example, the following [TextLabel](../reference/engine/classes/TextLabel.md) has [TextWrapped](../reference/engine/classes/TextLabel.md) enabled and an [AutomaticSize](../reference/engine/classes/GuiObject.md) of [Y](../reference/engine/enums/AutomaticSize.md), so when text overflows the width and wraps, the label expands vertically.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/automatic-sizing/customizing-textwrapping.mp4)







## Constraints

There are three types of **constraints** you can use for a user interface object: [size](#size), [text size](#text-size), and [aspect&nbsp;ratio](#aspect-ratio). To use a constraint, you must set it as a **child** of the [GuiObject](../reference/engine/classes/GuiObject.md) you want to constrain.

### Size

The [UISizeConstraint](../reference/engine/classes/UISizeConstraint.md) specifies a minimum and maximum size for a [GuiObject](../reference/engine/classes/GuiObject.md). This constraint ensures that the [GuiObject](../reference/engine/classes/GuiObject.md) doesn't become too small or large on different screen sizes.

For example, if you set the [MinSize](../reference/engine/classes/UISizeConstraint.md) property to 
`(200, 200)`
 and the [MaxSize](../reference/engine/classes/UISizeConstraint.md) property to 
`(400, 400)`
, the [GuiObject](../reference/engine/classes/GuiObject.md) cannot scale smaller than 200&times;200 pixels or larger than 400&times;400 pixels.



When a UI object is under control of both a layout structure such as [UIListLayout](../reference/engine/classes/UIListLayout.md) and a [UISizeConstraint](../reference/engine/classes/UISizeConstraint.md), the constraint will **override** the layout and control the object's size.



### Text size

The [UITextSizeConstraint](../reference/engine/classes/UITextSizeConstraint.md) specifies a minimum and maximum font size for a [GuiObject](../reference/engine/classes/GuiObject.md) with text, such as a [TextLabel](../reference/engine/classes/TextLabel.md), [TextButton](../reference/engine/classes/TextButton.md), or [TextBox](../reference/engine/classes/TextBox.md). This constraint ensures that the **text** within a [GuiObject](../reference/engine/classes/GuiObject.md) doesn't become illegible or too large.

If you enable the [TextScaled](../reference/engine/classes/TextLabel.md) property of the parent [GuiObject](../reference/engine/classes/GuiObject.md), the text size scales with the container's size and respects constraints even if the object becomes smaller or larger than the [MinTextSize](../reference/engine/classes/UITextSizeConstraint.md) and [MaxTextSize](../reference/engine/classes/UITextSizeConstraint.md) values.

For example, the following [TextLabel](../reference/engine/classes/TextLabel.md) object has a [UITextSizeConstraint](../reference/engine/classes/UITextSizeConstraint.md) with a [MinTextSize](../reference/engine/classes/UITextSizeConstraint.md) value of `50` and a MaxTextSize value of `80`. Even when the [TextLabel](../reference/engine/classes/TextLabel.md) becomes smaller, the font never becomes smaller than 50 pixels, and when the object becomes large, the font next exceeds 80 pixels.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UITextSizeConstraint.mp4)




Do not use [MinTextSize](../reference/engine/classes/UITextSizeConstraint.md) property values lower than `9` or the text will be difficult to read for many viewers.



### Aspect ratio

The [UIAspectRatioConstraint](../reference/engine/classes/UIAspectRatioConstraint.md) enforces a **width‑to‑height** aspect ratio on a [GuiObject](../reference/engine/classes/GuiObject.md) regardless of its core size, even if that size is set as a percentage of its parent. For example, inserting this constraint as a child of a [Frame](../reference/engine/classes/Frame.md) and setting the constraint's [AspectRatio](../reference/engine/classes/UIAspectRatioConstraint.md) property to `2` (`2:1`) keeps the frame's width at twice that of its height. Similarly, setting this constraint's [AspectRatio](../reference/engine/classes/UIAspectRatioConstraint.md) property to `0.5` (`0.5:1`) keeps the frame's width at half that of its height.

Setting this constraint's [AspectRatio](../reference/engine/classes/UIAspectRatioConstraint.md) to the default of `1` (`1:1`) is a convenient way to prevent non‑proportional scaling/stretching of an [ImageLabel](../reference/engine/classes/ImageLabel.md) with a square image asset, such as an [avatar thumbnail](../projects/assets/index.md#rbxthumb).



When a UI object is under control of both a layout structure such as [UIListLayout](../reference/engine/classes/UIListLayout.md) and a [UIAspectRatioConstraint](../reference/engine/classes/UIAspectRatioConstraint.md), the constraint will **override** the layout and control the object's size.

Related: [Subject index](../../Indexes/ui.md) · [Reference home](../../INDEX.md)
