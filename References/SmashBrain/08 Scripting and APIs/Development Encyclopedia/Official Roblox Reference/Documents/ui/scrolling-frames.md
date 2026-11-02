---
title: Scrolling frames — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: ui/scrolling-frames.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/ui/scrolling-frames.md
license: CC-BY-4.0 prose; MIT code samples
---

# Scrolling frames

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/ui/scrolling-frames.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

import Clipping from '../includes/ui/clipping.md'

A [ScrollingFrame](../reference/engine/classes/ScrollingFrame.md) consists of a customizable **canvas** and **scroll bars** with built‑in scrolling interactivity and different ways to customize how the scrolling works. [ScrollingFrame](../reference/engine/classes/ScrollingFrame.md) is ideal for displaying a lot of information in a confined space and it works well with [list](list-flex-layouts.md) and [grid](grid-table-layouts.md) layouts.

[Upstream media: Example ScrollingFrame on the screen containing a tabbed category bar and a list of magical items for the player to consider purchasing.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/ScrollingFrame-Example.jpg)

## Canvas

The **canvas** is the primary area of a [ScrollingFrame](../reference/engine/classes/ScrollingFrame.md) that can contain other [GuiObjects](../reference/engine/classes/GuiObject.md). Scrolling behavior automatically adapts in the following scenarios:

<table>
  <thead>
    <tr>
      <th>Frame Setup</th>
      <th>Result</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>The frame's [CanvasSize](../reference/engine/classes/ScrollingFrame.md) is taller than its overall height; specifically the total [CanvasSize.Y](../reference/engine/classes/ScrollingFrame.md) exceeds the total [Size.Y](../reference/engine/classes/ScrollingFrame.md).</td>
      <td>Vertical scrolling is enabled and a vertical scroll bar appears.</td>
    </tr>
    <tr>
      <td>The frame's [CanvasSize](../reference/engine/classes/ScrollingFrame.md) is wider than its overall width; specifically the total [CanvasSize.X](../reference/engine/classes/ScrollingFrame.md) exceeds the total [Size.X](../reference/engine/classes/ScrollingFrame.md).</td>
      <td>Horizontal scrolling is enabled and a horizontal scroll bar appears.</td>
    </tr>
    <tr>
      <td>The frame's [AutomaticCanvasSize](../reference/engine/classes/ScrollingFrame.md) is set to [Y](../reference/engine/enums/AutomaticSize.md) or [XY](../reference/engine/enums/AutomaticSize.md) and the total height of its contents (child [GuiObjects](https://create.roblox.com/docs/reference/engine/classes/GuiObject.md%29) exceed its total [Size.Y](../reference/engine/classes/ScrollingFrame.md).</td>
      <td>Vertical scrolling is enabled and a vertical scroll bar appears.</td>
    </tr>
    <tr>
      <td>The frame's [AutomaticCanvasSize](../reference/engine/classes/ScrollingFrame.md) is set to [X](../reference/engine/enums/AutomaticSize.md) or [XY](../reference/engine/enums/AutomaticSize.md) and the total width of its contents (child [GuiObjects](https://create.roblox.com/docs/reference/engine/classes/GuiObject.md%29) exceed its total [Size.X](../reference/engine/classes/ScrollingFrame.md).</td>
      <td>Horizontal scrolling is enabled and a horizontal scroll bar appears.</td>
    </tr>
  </tbody>
</table>

The [CanvasPosition](../reference/engine/classes/ScrollingFrame.md) property reflects the **current** positional offset of the canvas within the frame, in pixels, and it sets the position of scroll bars accordingly. Note that this property doesn't do anything if scroll bars aren't visible.

## Insets

A scrolling frame's [CanvasSize](../reference/engine/classes/ScrollingFrame.md) may be affected by the [VerticalScrollBarInset](../reference/engine/classes/ScrollingFrame.md) and/or [HorizontalScrollBarInset](../reference/engine/classes/ScrollingFrame.md) properties. In the following example diagram, a vertically scrolling frame uses a canvas width of 100%. With [VerticalScrollBarInset](../reference/engine/classes/ScrollingFrame.md) set to [None](../reference/engine/enums/ScrollBarInset.md) (default), the canvas extends to the full width of the scrolling frame, obscuring a slight amount of content under the scroll bar. In contrast, a [VerticalScrollBarInset](../reference/engine/classes/ScrollingFrame.md) setting of either [Always](../reference/engine/enums/ScrollBarInset.md) or [ScrollBar](../reference/engine/enums/ScrollBarInset.md) insets the canvas by the [ScrollBarThickness](../reference/engine/classes/ScrollingFrame.md) amount so that the canvas meets edge‑to‑edge with the scroll bar.





### None (Default)


[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/ScrollingFrame-Canvas-No-Inset.png)




### Always / ScrollBar


[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/ScrollingFrame-Canvas-Inset.png)





## Scroll bars

The frame's **scroll bars** reflect the current canvas position and provide automatic drag‑to‑scroll interactivity. For vertical scroll bars, the [VerticalScrollBarPosition](../reference/engine/classes/ScrollingFrame.md) property switches the bar's position to either the left or right of the canvas, but horizontal scroll bars can only be positioned below the canvas.

Scroll bar construction consists of three asset properties:

- [TopImage](../reference/engine/classes/ScrollingFrame.md) — Displays on the top of a vertical scroll bar, or the left of a horizontal scroll bar (rotated 90&deg; counterclockwise for a horizontal scroll bar).
- [MidImage](../reference/engine/classes/ScrollingFrame.md) — Spans the area between [TopImage](../reference/engine/classes/ScrollingFrame.md) and [BottomImage](../reference/engine/classes/ScrollingFrame.md) (rotated 90&deg; counterclockwise for a horizontal scroll bar).
- [BottomImage](../reference/engine/classes/ScrollingFrame.md) — Displays on the bottom of a vertical scroll bar, or the right of a horizontal scroll bar (rotated 90&deg; counterclockwise for a horizontal scroll bar).

[Upstream media: Diagram showing the three image asset elements which construct a scrolling frame](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/ScrollingFrame-Scroll-Bar-Elements.png)

Each image scales based on the [ScrollBarThickness](../reference/engine/classes/ScrollingFrame.md) property which changes the width of a vertical scroll bar or the height of a horizontal scroll bar.

Additional visual modifications can be made through the [ScrollBarImageColor3](../reference/engine/classes/ScrollingFrame.md) and [ScrollBarImageTransparency](../reference/engine/classes/ScrollingFrame.md) properties which tint the bar's image assets and modify its opacity, respectively.

## Clipping

<Clipping components={props.components} />

## Elasticity

By default, [ScrollingFrames](../reference/engine/classes/ScrollingFrame.md) exhibit elastic scrolling behavior on touch‑enabled devices, meaning that users can drag the canvas slightly further than its bounds and, upon release, the canvas will spring back to its minimum or maximum limit. If you want to remove the elastic behavior completely and ensure the canvas never scrolls past its limits, set the [ElasticBehavior](../reference/engine/classes/ScrollingFrame.md) property to [Never](../reference/engine/enums/ElasticBehavior.md).

Related: [Subject index](../../Indexes/ui.md) · [Reference home](../../INDEX.md)
