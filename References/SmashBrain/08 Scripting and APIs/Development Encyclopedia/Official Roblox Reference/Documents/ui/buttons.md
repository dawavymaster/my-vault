---
title: Text & image buttons — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: ui/buttons.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/ui/buttons.md
license: CC-BY-4.0 prose; MIT code samples
---

# Text & image buttons

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/ui/buttons.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

[GuiButtons](../reference/engine/classes/GuiButton.md) are [GuiObjects](../reference/engine/classes/GuiObject.md) that allow players to perform an action. You can customize these buttons to provide context and feedback, such as changing the visual appearance or [scripting](#script-buttons) audible feedback when a player interacts with a button.

There are two types of buttons which you can place [on‑screen](on-screen-containers.md) or [in‑game](in-experience-containers.md):

- A [TextButton](../reference/engine/classes/TextButton.md) is a rectangle with text that triggers the [Activated](../reference/engine/classes/GuiButton.md) and/or [SecondaryActivated](../reference/engine/classes/GuiButton.md) event on click/tap.

- An [ImageButton](../reference/engine/classes/ImageButton.md) is a rectangle with an image that triggers the [Activated](../reference/engine/classes/GuiButton.md) and/or [SecondaryActivated](../reference/engine/classes/GuiButton.md) event on click/tap. It features additional states for swapping the image on player hover or press.

## Buttons on the screen

Buttons [on the screen](on-screen-containers.md) are useful to quickly guide players to various menus or pages. To add this type of button:

1. In the [Explorer](../studio/explorer.md) window, hover over [StarterGui](../reference/engine/classes/StarterGui.md), click the &CirclePlus; button, and insert a [ScreenGui](../reference/engine/classes/ScreenGui.md).
2. Hover over the new [ScreenGui](../reference/engine/classes/ScreenGui.md), click the &CirclePlus; button, and insert either a [TextButton](../reference/engine/classes/TextButton.md) or [ImageButton](../reference/engine/classes/ImageButton.md).

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/button-text-input/ImageButton-Screen-New.jpg)

## Buttons on part faces

Buttons on a part are useful for allowing players to interact with parts. For
example, you can let players step on a button to complete an action.

To add a button to the face of a part:

1. In the [Explorer](../studio/explorer.md) window, hover over the **part**, click the &CirclePlus; button, and insert a [SurfaceGui](../reference/engine/classes/SurfaceGui.md).
2. Hover over the new [SurfaceGui](../reference/engine/classes/SurfaceGui.md), click the &CirclePlus; button, and insert either a [TextButton](../reference/engine/classes/TextButton.md) or [ImageButton](../reference/engine/classes/ImageButton.md).

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/button-text-input/ImageButton-SurfaceGui-New.jpg)

   

   If you don't see the button, try choosing a different face ([Top](../reference/engine/enums/NormalId.md), [Bottom](../reference/engine/enums/NormalId.md), [Front](../reference/engine/enums/NormalId.md), [Back](../reference/engine/enums/NormalId.md), [Left](../reference/engine/enums/NormalId.md), or [Right](https://create.roblox.com/docs/reference/engine/enums/NormalId.md%29) for the [Face](../reference/engine/classes/SurfaceGui.md) property of the [SurfaceGui](../reference/engine/classes/SurfaceGui.md).
   


## Button appearance

Both [TextButton](../reference/engine/classes/TextButton.md) and [ImageButton](../reference/engine/classes/ImageButton.md) inherit from [GuiObject](../reference/engine/classes/GuiObject.md) which contains properties like [BackgroundColor3](../reference/engine/classes/GuiObject.md), [Rotation](../reference/engine/classes/GuiObject.md), and [Size](../reference/engine/classes/GuiObject.md). Buttons also accept the [appearance modifiers](appearance-modifiers.md) common to most UI objects.

Unique to [TextButton](../reference/engine/classes/TextButton.md) are various properties to change its visual appearance:

- [FontFace](../reference/engine/classes/TextButton.md) — The font used to render text.
- [Text](../reference/engine/classes/TextButton.md) — The text string rendered on the button.
- [TextSize](../reference/engine/classes/TextButton.md) — The line height of text in offsets.
- [TextColor3](../reference/engine/classes/TextButton.md) — Color of the rendered text.

An [ImageButton](../reference/engine/classes/ImageButton.md) has several properties to change its visual appearance, including hover and pressed image variants to indicate a player's interaction with the button:

- [Image](../reference/engine/classes/ImageButton.md) — The image that displays when a player is not interacting with the [ImageButton](../reference/engine/classes/ImageButton.md).
- [HoverImage](../reference/engine/classes/ImageButton.md) — The image that displays when a player is hovering their cursor over the [ImageButton](../reference/engine/classes/ImageButton.md).
- [PressedImage](../reference/engine/classes/ImageButton.md) — The image that displays when a player clicks/taps the [ImageButton](../reference/engine/classes/ImageButton.md).

<GridContainer numColumns="4">
  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/button-text-input/ImageButton-State-Normal.png)
    
Normal

  

  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/button-text-input/ImageButton-State-Hover.png)
    
Hover

  

  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/button-text-input/ImageButton-State-Pressed.png)
    
Pressed

  

</GridContainer>

## Script buttons

You can script an action when a player presses a button by connecting the button to the [GuiButton.Activated](../reference/engine/classes/GuiButton.md) event, or to [GuiButton.SecondaryActivated](../reference/engine/classes/GuiButton.md) for cross‑platform secondary input like right‑click on desktop and long press on mobile. For example, when you parent the following [LocalScript](../reference/engine/classes/LocalScript.md) to a button, the button changes to a random color every time a player clicks/taps it.

```lua
local button = script.Parent
local RNG = Random.new()

local function onButtonActivated()
	-- Randomize the button color
	button.BackgroundColor3 = Color3.fromHSV(RNG:NextNumber(), 1, 1)
end

button.Activated:Connect(onButtonActivated)
```

Related: [Subject index](../../Indexes/ui.md) · [Reference home](../../INDEX.md)
