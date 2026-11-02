---
title: Position and size UI objects — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: ui/position-and-size.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/ui/position-and-size.md
license: CC-BY-4.0 prose; MIT code samples
---

# Position and size UI objects

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/ui/position-and-size.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

Unless UI objects are under control of a [layout structure](#layout-structures) or a [size modifier/constraint](size-modifiers.md), you have complete control over their [position](#position) and [size](#size). You can also set the Z‑index [layering](#zindex) order in which objects overlap.

## Core properties

All [GuiObjects](../reference/engine/classes/GuiObject.md) share a core set of properties to [position](#position), [size](#size), [anchor](#anchorpoint), and [layer](#zindex) them within an on‑screen or in-game container.

### Position

The [Position](../reference/engine/classes/GuiObject.md) property is a [UDim2](../reference/engine/datatypes/UDim2.md) coordinate set that positions the object along the **X** and **Y** axes. A [UDim2](../reference/engine/datatypes/UDim2.md) is represented by both [Scale](../reference/engine/datatypes/UDim.md) and [Offset](../reference/engine/datatypes/UDim.md) values for each axis:

- [Scale](../reference/engine/datatypes/UDim.md) values represent a **percentage** of the container's size along the corresponding axis, additive of any [Offset](../reference/engine/datatypes/UDim.md) values.
- [Offset](../reference/engine/datatypes/UDim.md) values represent how many **pixels** to shift the object on the corresponding axis, additive of any [Scale](../reference/engine/datatypes/UDim.md) values.



[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/misc/UDim2-Components.png)



To edit the position of a selected [GuiObject](../reference/engine/classes/GuiObject.md), click the **Position** field in the [Properties](../studio/properties.md) window and enter a new [UDim2](../reference/engine/datatypes/UDim2.md) coordinate set.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/properties/GuiObject-Position.png)

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/misc/Scale-Offset-Positioning.png)



Brackets and spaces are **optional** when entering a [UDim2](../reference/engine/datatypes/UDim2.md) in Studio&nbsp;&mdash; you can simply enter the four values separated by commas, for instance `0.25,40,0.1,20`, and Studio will infer the intended value set.

Studio also infers the intended value set when a single number is entered. For example, entering simply `0.5` will be converted to 
`{0.5, 0},{0.5, 0}`
 since `0.5` is likely a **Scale** value of 50%. Conversely, entering `20` will be converted to 
`{0, 20},{0, 20}`
 since `20` is likely an **Offset** value of 20 pixels and not a scale of 2000%.



### Size

The [Size](../reference/engine/classes/GuiObject.md) property is a [UDim2](../reference/engine/datatypes/UDim2.md) coordinate set that sizes the object along the **X** and **Y** axes. A [UDim2](../reference/engine/datatypes/UDim2.md) is represented by both [Scale](../reference/engine/datatypes/UDim.md) and [Offset](../reference/engine/datatypes/UDim.md) values for each axis:

- **Scale** &mdash; Values that represent a **percentage** of the container's size along the corresponding axis, additive to any **Offset** values.
- **Offset** &mdash; Values that represent the object's **pixel** size along the corresponding axis, additive to any **Scale** values.

To edit the size of a selected [GuiObject](../reference/engine/classes/GuiObject.md), click the **Size** field in the [Properties](../studio/properties.md) window and enter a new [UDim2](../reference/engine/datatypes/UDim2.md) coordinate set.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/properties/GuiObject-Size.png)

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/misc/Scale-Sizing.png)



Brackets and spaces are **optional** when entering a [UDim2](../reference/engine/datatypes/UDim2.md) in Studio&nbsp;&mdash; you can simply enter the four values separated by commas, for instance `0.75,0,0.25,0`, and Studio will infer the intended value set.

Studio also infers the intended value set when a single number is entered. For example, entering simply `0.5` will be converted to 
`{0.5, 0},{0.5, 0}`
 since `0.5` is likely a **Scale** value of 50%. Conversely, entering `20` will be converted to 
`{0, 20},{0, 20}`
 since `20` is likely an **Offset** value of 20 pixels and not a scale of 2000%.



### AnchorPoint

The [AnchorPoint](../reference/engine/classes/GuiObject.md) property defines the **origin point** from where the object changes [position](#position) and [size](#size). The default [AnchorPoint](../reference/engine/classes/GuiObject.md) values are 
`(0, 0)`
 which places the anchor in the top‑left corner of the object.

[AnchorPoint](../reference/engine/classes/GuiObject.md) values are a **fraction** from `0` to `1`, relative to the [size](#size) of the object, meaning an object with [AnchorPoint](../reference/engine/classes/GuiObject.md) values of 
`(0.5, 0.5)`
 places the anchor point halfway (50%) through the object both horizontally and vertically, and any changes to its [position](#position) or [size](#size) both move and scale outward from this point.



  

		[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/misc/Anchor-Points.png)
	

	

		[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/misc/Anchor-Point-Scaling.png)
	




To view and edit the anchor point of a selected [GuiObject](../reference/engine/classes/GuiObject.md):

1. In the [Properties](../studio/properties.md) window, click inside the **AnchorPoint** field.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/properties/GuiObject-AnchorPoint.png)

2. Enter a new [Vector2](../reference/engine/datatypes/Vector2.md) coordinate and press <kbd>Enter</kbd>.

    

    Studio infers the intended value pair when a single number is entered. For example, entering simply `0.5` will be converted to 
`0.5, 0.5`
 for a center anchor point.
   


### ZIndex

The [ZIndex](../reference/engine/classes/GuiObject.md) property defines the layer order in which [GuiObjects](../reference/engine/classes/GuiObject.md) render and overlap each other. If you want to create new rendering layers, you must set the [ZIndex](../reference/engine/classes/GuiObject.md) property to different positive or negative integer values for each object.

For UI containers like [ScreenGui](../reference/engine/classes/ScreenGui.md), the default [ZIndexBehavior](../reference/engine/classes/ScreenGui.md) always renders children above their parents, and each child's [ZIndex](../reference/engine/classes/GuiObject.md) is used to decide the order in which it renders over others.

To edit an object's [ZIndex](../reference/engine/classes/GuiObject.md), locate **ZIndex** in the [Properties](../studio/properties.md) window and enter a new integer value.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/properties/GuiObject-ZIndex.png)

## Layout structures

Layout structures let you quickly organize and display [GuiObjects](../reference/engine/classes/GuiObject.md), for example into a horizontal or vertical [list](list-flex-layouts.md), a [grid](grid-table-layouts.md#grid-layout) of equally‑sized tiles, a [page sequence](page-layouts.md), and more. Layouts typically override or influence the [position](#position)/[size](#size) of objects under their control.

<table>
<thead>
  <tr>
    <th>Layout</th>
    <th>Description</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>[List](grid-table-layouts.md#grid-layout)</td>
    <td>[UIListLayout](../reference/engine/classes/UIListLayout.md) positions sibling [GuiObjects](../reference/engine/classes/GuiObject.md) into horizontal rows or vertical columns within their parent container.</td>
  </tr>
	<tr>
    <td>[Grid](grid-table-layouts.md#grid-layout)</td>
    <td>[UIGridLayout](../reference/engine/classes/UIGridLayout.md) positions sibling [GuiObjects](../reference/engine/classes/GuiObject.md) in a grid of uniform cells of the same size within their parent container.</td>
  </tr>
	<tr>
    <td>[Table](grid-table-layouts.md#table-layout)</td>
    <td>[UITableLayout](../reference/engine/classes/UITableLayout.md) positions sibling [GuiObjects](../reference/engine/classes/GuiObject.md) and their children into table format.</td>
  </tr>
	<tr>
    <td>[Page](page-layouts.md)</td>
    <td>[UIPageLayout](../reference/engine/classes/UIPageLayout.md) organizes its sibling [GuiObjects](../reference/engine/classes/GuiObject.md) into unique pages that you can transition to through scripting.</td>
  </tr>
</tbody>
</table>

## Cross-platform factors

Roblox is inherently [cross‑platform](../projects/cross-platform.md), as players can discover and join games on their phone or tablet, then later continue where they left off on their PC or console. You should design your Roblox games to be accessible and enjoyable on **all** platforms that you choose to support, instead of optimizing for one platform and neglecting others.

### Reserved zones

On mobile devices, the default controls occupy a portion of the bottom-left and bottom-right corners of the screen. When you design a game's UI, avoid placing important info or virtual buttons in these zones.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/misc/Touch-Reserved-Zones.png)

### Thumb zones

Most mobile players use two thumbs &mdash; one on the virtual thumbstick and one on the jump button. Depending on the physical size of the device and the player's hands, reaching too far from the bottom corners becomes uncomfortable or impossible, so you should avoid placing frequently‑used buttons outside of easy‑to‑reach zones.





[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/misc/Thumb-Zones-Phone-Reachable.png)


Button comfortably within reach of player's right thumb






[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/misc/Thumb-Zones-Phone-Non-Reachable.png)


Button difficult to reach unless player stretches hand or thumb









Remember that comfortable thumb zones differ between phones and tablets because tablets have a larger screen. A button placed 40% below the screen's top edge is reachable on a phone but almost unreachable on a tablet.





[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/misc/Thumb-Zones-Tablet-Reachable.png)


Button 40% from top edge of phone, within reach of player's thumb






[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/misc/Thumb-Zones-Tablet-Non-Reachable.png)


Button 40% from top edge of tablet, difficult to reach without stretching







A reliable approach on both phones and tablets is **relative** positioning of custom buttons near frequently‑used controls like the default jump button, placing them within easy reach.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/misc/Custom-Buttons-Near-Jump.png)

The following code, placed in a client-side script within [StarterPlayerScripts](../reference/engine/classes/StarterPlayerScripts.md), fetches the position of the jump button and creates a placeholder [button](buttons.md) 20 pixels to its left.

```lua title="Client Script - Custom Button Near Jump Button"
local Players = game:GetService("Players")
local UserInputService = game:GetService("UserInputService")

local player = Players.LocalPlayer
local playerGui = player:WaitForChild("PlayerGui")

if UserInputService.TouchEnabled then
	-- Wait for jump button to be fully loaded
	while not (playerGui:FindFirstChild("JumpButton", true) and playerGui:FindFirstChild("JumpButton", true).IsLoaded) do
		task.wait()
	end
	local jumpButton = playerGui:FindFirstChild("JumpButton", true)

	-- Place new custom button to left of jump button
	local customButton = Instance.new("ImageButton")
	customButton.AnchorPoint = Vector2.new(1, 1)
	customButton.Size = UDim2.fromOffset(jumpButton.Size.X.Offset * 0.8, jumpButton.Size.Y.Offset * 0.8)
	customButton.Position = jumpButton.Position + UDim2.fromOffset(-20, jumpButton.Size.Y.Offset)
	customButton.Parent = jumpButton.Parent
else
	warn("Device is not touch-enabled or Studio is not emulating a touch-enabled device!")
end
```

### Context-based UI

Screen space is limited on mobile devices, so you should show only the most vital information during active gameplay. For example, if your game includes a special input action to open doors and treasure chests, it doesn't make sense to constantly show an "open" button on the screen. Instead, use a [proximity prompt](proximity-prompts.md) or similar method to accept input only when the character approaches a door or chest.



  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/misc/Contextual-Button.png)
  
Custom button that you display only when character is near a door or chest

Related: [Subject index](../../Indexes/ui.md) · [Reference home](../../INDEX.md)
