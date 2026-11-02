---
title: User interface — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: ui/index.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/ui/index.md
license: CC-BY-4.0 prose; MIT code samples
---

# User interface

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/ui/index.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

You can quickly create high-quality graphical user interfaces with minimal scripting requirements using built-in [UI objects](#ui-objects). Depending on where you create it, UI renders either [on-screen](#on-screen-ui) or [within a game's 3D world](#in-game-ui).

## On-screen UI

[On-screen containers](on-screen-containers.md) hold UI objects that you want to display on a player's screen, including [frames](frames.md), [labels](labels.md), [buttons](buttons.md), and more. All on-screen UI objects and code are stored and changed on the client.



[Upstream media: Example ScreenGui with various GuiObject children, including a Frame, TextLabel, TextBox, and ImageButton.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/ScreenGui-Example.jpg)



## In-game UI

[In-game containers](in-experience-containers.md) such as [SurfaceGuis](../reference/engine/classes/SurfaceGui.md) and [BillboardGuis](../reference/engine/classes/BillboardGui.md) hold UI objects that you want to display within your game's 3D world.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/in-experience/Showcase.mp4)


## UI objects

Most UI elements are [GuiObjects](../reference/engine/classes/GuiObject.md), 2D graphical user interface objects that you can parent to containers. The four most common are [frames](frames.md), [labels](labels.md), [buttons](buttons.md), and [text input](text-input.md) objects.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/ScreenGui-Example.jpg)

<table>
<thead>
  <tr>
    <th>Object</th>
    <th>Description</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>[Frame](frames.md)</td>
    <td>[Frames](../reference/engine/classes/Frame.md) act as containers for other UI objects. When you manipulate frames, you also manipulate the objects they contain.</td>
  </tr>
	<tr>
    <td>[Label](labels.md)</td>
    <td>[TextLabel](../reference/engine/classes/TextLabel.md) and [ImageLabel](../reference/engine/classes/ImageLabel.md) objects allow you to display customizable text and images.</td>
  </tr>
	<tr>
    <td>[Button](buttons.md)</td>
    <td>[TextButton](../reference/engine/classes/TextButton.md) and [ImageButton](../reference/engine/classes/ImageButton.md) objects allow users to prompt an action.</td>
  </tr>
	<tr>
    <td>[Text&nbsp;Input](text-input.md)</td>
    <td>[TextBox](../reference/engine/classes/TextBox.md) objects allow users to input text.</td>
  </tr>
</tbody>
</table>

Using the [Position](../reference/engine/classes/GuiObject.md), [Size](../reference/engine/classes/GuiObject.md), [AnchorPoint](../reference/engine/classes/GuiObject.md), and [ZIndex](../reference/engine/classes/GuiObject.md) properties, you have complete control on how to [position](position-and-size.md#position), [size](position-and-size.md#size), and [layer](position-and-size.md#zindex) [GuiObjects](../reference/engine/classes/GuiObject.md). You can also use [tweening](animation.md) to transition a [GuiObject](../reference/engine/classes/GuiObject.md) smoothly from one state to another and provide dynamic visual feedback.

## Layout and design

Beyond basic properties for adjusting position and size, Roblox also provides layout structures like [list/flex](list-flex-layouts.md) and [grid](grid-table-layouts.md), as well as [size modifiers](size-modifiers.md) and [appearance modifiers](appearance-modifiers.md).



	[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UIListLayout-Example.png)
	
[UIListLayout](../reference/engine/classes/UIListLayout.md) for horizontal or vertical item sequences




<GridContainer numColumns="2">
  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UIStroke-Color-Solid.png)
    
[UIStroke](../reference/engine/classes/UIStroke.md) on [TextLabel](../reference/engine/classes/TextLabel.md)

  

  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UIStroke-Color-Gradient.png)
    
[UIStroke](../reference/engine/classes/UIStroke.md) with [UIGradient](../reference/engine/classes/UIGradient.md)

  

</GridContainer>

## Universal styling

[Universal styling](styling/index.md) is a Roblox solution to stylesheets, similar to CSS, that lets you declare and globally apply overrides to UI instance properties. This engine‑level support is the foundation for the [Style&nbsp;Editor](styling/editor.md) and the end‑to‑end token pipeline.

## Interactive frameworks

In addition to the core [user interface objects](#ui-objects), the following frameworks provide built‑in and customizable interactivity for your games.

### Proximity prompts

[Proximity prompts](proximity-prompts.md) are unique built-in UI objects which prompt user interaction to trigger an action when they approach in-game objects such as doors, light switches, and buttons.

[Upstream media: Proximity prompts used in a variety of implementations in the 3D world](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/proximity-prompt/Showcase.mp4)


### UI drag detectors

[UI drag detectors](ui-drag-detectors.md) facilitate and encourage interaction with 2D user interface elements such as sliders, spinners, and more.

[Upstream media: How to add UI Drag Detectors and Drag in Edit Mode](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-drag-detectors/Showcase.mp4)


### 3D drag detectors

[3D drag detectors](3D-drag-detectors.md) encourage physical interaction with 3D objects in a game, such as opening doors and drawers, sliding a part around, grabbing and tossing a bowling ball, pulling back and firing a slingshot, and much more.

[Upstream media: Drag detectors used in a variety of implementations in the 3D world](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/3D-drag-detectors/Showcase.mp4)

Related: [Subject index](../../Indexes/ui.md) · [Reference home](../../INDEX.md)
