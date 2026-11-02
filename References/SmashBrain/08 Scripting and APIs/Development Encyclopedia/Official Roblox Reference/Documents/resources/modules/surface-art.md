---
title: Surface Art — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: resources/modules/surface-art.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/resources/modules/surface-art.md
license: CC-BY-4.0 prose; MIT code samples
---

# Surface Art

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/resources/modules/surface-art.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

Players often enjoy feeling like they're a part of constructing the space they're in. The **SurfaceArt** [developer module](index.md) lets players literally leave their mark in a game.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/developer-modules/surface-art/Showcase.mp4)




By default, a player can place 2 pieces of art across all of the tagged surfaces in the workspace. All of a player's art will be removed when they leave the game.



## Module Usage

### Installation

To use the **SurfaceArt** module in a game:

1. From Studio's **Window** menu or **Home** tab toolbar, open the [Toolbox](../../projects/assets/toolbox.md) and select the **Creator Store** tab.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/toolbox/Creator-Store-Tab.png)

1. Make sure the **Models** sorting is selected, then click the **See&nbsp;All** button for **Categories**.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/toolbox/Creator-Store-Categories-See-All.png)

1. Locate and click the **Packages** tile.

1. Locate the **Surface Art** module and click it, or drag-and-drop it into the 3D view.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/developer-modules/surface-art/Toolbox-Icon.png)

1. In the [Explorer](../../studio/explorer.md) window, move the entire **SurfaceArt** model into [ReplicatedStorage](../../reference/engine/classes/ReplicatedStorage.md). Upon running the game the module will begin running.

### Positioning the Canvas

The module comes with one **SurfaceCanvas** model that you can position in the 3D world. This model is what players will interact with to place art on its surface.

1. Locate the **SurfaceCanvas** mesh inside the **Workspace** folder of the module's main folder.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/developer-modules/surface-art/Bundled-Mesh-Explorer.png)

1. Move it into the top-level **Workspace** hierarchy and position it where desired.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/developer-modules/surface-art/Position-Canvas.jpg)

1. Upon publishing/running a test session, players will be able to interact with the object via a [ProximityPrompt](../../reference/engine/classes/ProximityPrompt.md) and place art on the defined surface.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/developer-modules/surface-art/SurfaceArt-UI.jpg)



	It is not required that you use the packaged mesh for placing art. The module uses [CollectionService](../../reference/engine/classes/CollectionService.md) to locate parts tagged as `SurfaceCanvas` and make them operate as canvases. Any tagged canvas must be a [BasePart](../../reference/engine/classes/BasePart.md) and it should have an [attribute](../../studio/properties.md#instance-attributes) defining the surface face as outlined in [Changing the Canvas Face](#changing-the-canvas-face).



### Changing the Canvas Face

Under the hood, the module uses a [SurfaceGui](../../reference/engine/classes/SurfaceGui.md) to display art items. To configure which surface the art appears on:

1. Select the **SurfaceCanvas** mesh.
1. At the bottom of the **Properties** window, locate the **SurfaceCanvasFace** attribute with a default value of **Right**.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/developer-modules/surface-art/Canvas-Attribute.png)

1. Click the attribute and enter one of six values that describe a [NormalId](../../reference/engine/enums/NormalId.md).

<table>
<thead>
	<tr>
		<th>Attribute Value</th>
		<th>Corresponding Normal ID</th>
	</tr>
</thead>
<tbody>
	<tr>
		<td>**Front**</td>
		<td>[NormalId.Front](../../reference/engine/enums/NormalId.md)</td>
	</tr>
	<tr>
		<td>**Back**</td>
		<td>[NormalId.Back](../../reference/engine/enums/NormalId.md)</td>
	</tr>
	<tr>
		<td>**Right**</td>
		<td>[NormalId.Right](../../reference/engine/enums/NormalId.md)</td>
	</tr>
	<tr>
		<td>**Left**</td>
		<td>[NormalId.Left](../../reference/engine/enums/NormalId.md)</td>
	</tr>
	<tr>
		<td>**Top**</td>
		<td>[NormalId.Top](../../reference/engine/enums/NormalId.md)</td>
	</tr>
	<tr>
		<td>**Bottom**</td>
		<td>[NormalId.Bottom](../../reference/engine/enums/NormalId.md)</td>
	</tr>
</tbody>
</table>

### Using Custom Art Assets



Currently, the surface art module only supports using the same set of assets for all tagged canvases.



To better fit the theme of your game, you may use your own set of custom assets instead of the defaults. This can be done via the [configure](#configure) function, called from a [Script](../../reference/engine/classes/Script.md) in **ServerScriptService**.

```lua title="Script" highlight="5-14, 16-18"
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local SurfaceArt = require(ReplicatedStorage.SurfaceArt)

local customAssets = {
	CustomAsset1 = {
		name = "Custom Asset 1",
		assetId = "rbxassetid://7322508294",
	},
	CustomAsset2 = {
		name = "Custom Asset 2",
		assetId = "rbxassetid://7322547665",
	},
}

SurfaceArt.configure({
	assets = customAssets,
})
```

### Clearing All Canvases

To remove all existing art from all canvases in the world, call the [removeAllArt](#removeallart) function from a [Script](../../reference/engine/classes/Script.md).

```lua title="Script" highlight="5"
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local SurfaceArt = require(ReplicatedStorage.SurfaceArt)

SurfaceArt.removeAllArt()
```

### Showing Custom Effects

There may be cases where you'd like to include additional visual effects when an artwork is placed. This module exposes an event called [artChanged](#artchanged) on the client that you can connect to and add your own logic.

```lua title="LocalScript" highlight="22"
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local SurfaceArt = require(ReplicatedStorage.SurfaceArt)

local function createParticleEmitter(canvas, position)
	local attachment = Instance.new("Attachment")
	attachment.Position = canvas.CFrame:PointToObjectSpace(position)
	attachment.Axis = Vector3.new(0, 0, 1)
	attachment.SecondaryAxis = Vector3.new(1, 0, 0)
	attachment.Parent = canvas

	local particleEmitter = Instance.new("ParticleEmitter")
	particleEmitter.Speed = NumberRange.new(50)
	particleEmitter.Rate = 50
	particleEmitter.Color = ColorSequence.new(Color3.fromRGB(128, 254, 7))
	particleEmitter.SpreadAngle = Vector2.new(35, 35)
	particleEmitter.Parent = attachment

	return attachment
end

SurfaceArt.artChanged:Connect(function(canvas, spot, spotPosition, artId, ownerId)
	if artId then
		-- Show some sparkles for 3 seconds
		task.spawn(function()
			local emitterAttachment = createParticleEmitter(canvas, spotPosition)
			task.wait(3)
			emitterAttachment:Destroy()
		end)
	end
end)
```

## API Reference

### Types

#### SurfaceArtAsset

Images to be used as art for the canvas are represented by a table with two values.

<table>
<thead>
	<tr>
		<th>Key</th>
		<th>Description</th>
	</tr>
</thead>
<tbody>
	<tr>
		<td>`name`</td>
		<td>Metadata display name.</td>
	</tr>
	<tr>
		<td>`assetId`</td>
		<td>Asset ID of the image to include.</td>
	</tr>
</tbody>
</table>

### Functions

#### configure



configure(config: [table](https://create.roblox.com/docs/reference/engine/libraries/table.md%29)



Overrides default configuration options through the following keys/values in the `config` table. This function can only be called from a [Script](../../reference/engine/classes/Script.md).





### General



<table>
<thead>
	<tr>
		<th>Key</th>
		<th>Description</th>
		<th>Default</th>
	</tr>
</thead>
<tbody>
	<tr>
		<td>`enabled`</td>
		<td>Toggles the module's functionality on or off.</td>
		<td>true</td>
	</tr>
	<tr>
		<td>`assets`</td>
		<td>List of [SurfaceArtAsset](#surfaceartasset) types.</td>
		<td>(see&nbsp;code&nbsp;below)</td>
	</tr>
	<tr>
		<td>`quotaPerPlayer`</td>
		<td>Maximum number of art pieces that can be placed by each player.</td>
		<td>2</td>
	</tr>
</tbody>
</table>





### Appearance



<table>
<thead>
	<tr>
		<th>Key</th>
		<th>Description</th>
		<th>Default</th>
	</tr>
</thead>
<tbody>
	<tr>
		<td>`rowsPerCanvas`</td>
		<td>Number of rows in the canvas grid.</td>
		<td>2</td>
	</tr>
	<tr>
		<td>`colsPerCanvas`</td>
		<td>Number of columns in the canvas grid.</td>
		<td>5</td>
	</tr>
	<tr>
		<td>`itemsPerPage`</td>
		<td>Number of items to skip when paging left and right.</td>
		<td>3</td>
	</tr>
	<tr>
		<td>`canvasPaddingLeft`</td>
		<td>Left padding for the surface canvas ([UDim](https://create.roblox.com/docs/reference/engine/datatypes/UDim.md%29).</td>
		<td>(0, 8)</td>
	</tr>
	<tr>
		<td>`canvasPaddingRight`</td>
		<td>Right padding for the surface canvas ([UDim](https://create.roblox.com/docs/reference/engine/datatypes/UDim.md%29).</td>
		<td>(0, 8)</td>
	</tr>
	<tr>
		<td>`canvasPaddingTop`</td>
		<td>Top padding for the surface canvas ([UDim](https://create.roblox.com/docs/reference/engine/datatypes/UDim.md%29).</td>
		<td>(0, 8)</td>
	</tr>
	<tr>
		<td>`canvasPaddingBottom`</td>
		<td>Bottom padding for the surface canvas ([UDim](https://create.roblox.com/docs/reference/engine/datatypes/UDim.md%29).</td>
		<td>(0, 8)</td>
	</tr>
	<tr>
		<td>`promptImage`</td>
		<td>Icon shown in the proximity prompt to enter art selection view.</td>
		<td>"rbxassetid://8076723774"</td>
	</tr>
	<tr>
		<td>`leftArrowPageImage`</td>
		<td>Image for the left arrow to flip to the previous page.</td>
		<td>"rbxassetid://6998633654"</td>
	</tr>
	<tr>
		<td>`leftArrowItemImage`</td>
		<td>Image for the left arrow to select the previous art item.</td>
		<td>"rbxassetid://8072765021"</td>
	</tr>
	<tr>
		<td>`rightArrowPageImage`</td>
		<td>Image for the right arrow to flip to the next page.</td>
		<td>"rbxassetid://6998635824"</td>
	</tr>
	<tr>
		<td>`rightArrowItemImage`</td>
		<td>Image for the right arrow to select the next art item.</td>
		<td>"rbxassetid://8072764852"</td>
	</tr>
</tbody>
</table>





### Interaction



<table>
<thead>
	<tr>
		<th>Key</th>
		<th>Description</th>
		<th>Default</th>
	</tr>
</thead>
<tbody>
	<tr>
		<td>`promptKeyCode`</td>
		<td>Keyboard shortcut used to activate the prompt to enter art selection ([KeyCode](https://create.roblox.com/docs/reference/engine/enums/KeyCode.md%29).</td>
		<td>[E](../../reference/engine/enums/KeyCode.md)</td>
	</tr>
	<tr>
		<td>`promptRequiresLineOfSight`</td>
		<td>Boolean value that determines if the proximity prompt has to be in line of sight between user and canvas.</td>
		<td>true</td>
	</tr>
	<tr>
		<td>`promptMaxActivationDistance`</td>
		<td>Maximum distance a player's character can be from the canvas for the prompt to appear.</td>
		<td>10</td>
	</tr>
	<tr>
		<td>`promptExclusivity`</td>
		<td>[ProximityPromptExclusivity](../../reference/engine/enums/ProximityPromptExclusivity.md) specifying which prompts can be shown at the same time.</td>
		<td>[OnePerButton](../../reference/engine/enums/ProximityPromptExclusivity.md)</td>
	</tr>
	<tr>
		<td>`usePageHotkeys`</td>
		<td>Whether page hotkeys are used. If true, `nextPageKey` and `prevPageKey` are used to cycle between pages.</td>
		<td>true</td>
	</tr>
	<tr>
		<td>`nextPageKey`</td>
		<td>Key used to cycle to the next page of artwork ([KeyCode](https://create.roblox.com/docs/reference/engine/enums/KeyCode.md%29).</td>
		<td>[E](../../reference/engine/enums/KeyCode.md)</td>
	</tr>
	<tr>
		<td>`nextItemKey`</td>
		<td>Key used to cycle to the next item of artwork ([KeyCode](https://create.roblox.com/docs/reference/engine/enums/KeyCode.md%29).</td>
		<td>[Right](../../reference/engine/enums/KeyCode.md)</td>
	</tr>
	<tr>
		<td>`prevPageKey`</td>
		<td>Key used to cycle to the previous page of artwork ([KeyCode](https://create.roblox.com/docs/reference/engine/enums/KeyCode.md%29).</td>
		<td>[Q](../../reference/engine/enums/KeyCode.md)</td>
	</tr>
	<tr>
		<td>`prevItemKey`</td>
		<td>Key used to cycle to the previous item of artwork ([KeyCode](https://create.roblox.com/docs/reference/engine/enums/KeyCode.md%29).</td>
		<td>[Left](../../reference/engine/enums/KeyCode.md)</td>
	</tr>
</tbody>
</table>






```lua title="Script" highlight="5-9"
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local SurfaceArt = require(ReplicatedStorage.SurfaceArt)

SurfaceArt.configure({
	quotaPerPlayer = 4,
	promptKeyCode = Enum.KeyCode.T,
	promptMaxActivationDistance = 8,
})
```

#### getCanvases



getCanvases(): [table](../../reference/engine/libraries/table.md)



Returns all of the canvases tagged with the `SurfaceCanvas` tag.

```lua title="Script" highlight="5"
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local SurfaceArt = require(ReplicatedStorage.SurfaceArt)

local canvases = SurfaceArt.getCanvases()
```

#### placeArt



placeArt(player: [Player](../../reference/engine/classes/Player.md), canvas: [BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart.md%29)



Places an art piece programmatically on behalf of a player. Note that the `canvas` object must be tagged with the `SurfaceCanvas` tag when the server is initialized. It is recommended to use this only with a canvas returned from [getCanvases](#getcanvases).

```lua title="Script" highlight="9-10"
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local SurfaceArt = require(ReplicatedStorage.SurfaceArt)

local remoteEvent = ReplicatedStorage:WaitForChild("SurfaceArtRemoteEvent")

remoteEvent.OnServerEvent:Connect(function(player)
	-- Place the Bloxy Award from default art assets into the first canvas
	local canvases = SurfaceArt.getCanvases()
	SurfaceArt.placeArt(player, canvases[1], "BloxyAward")
end)
```

#### removeAllArt



removeAllArt()



Removes all artwork from all surfaces.

```lua title="Script" highlight="5"
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local SurfaceArt = require(ReplicatedStorage.SurfaceArt)

SurfaceArt.removeAllArt()
```

### Events

#### artChanged

Fires when an artwork is changed at a particular location on a canvas. When an artwork is removed, `artId` will be `nil`. Note that a [Vector3](../../reference/engine/datatypes/Vector3.md) value is passed as the third parameter to the event handler so that you can position a [custom effect](#showing-custom-effects) at the exact position where the artwork is placed. This event can only be connected in a [LocalScript](../../reference/engine/classes/LocalScript.md).

<table size="small">
<thead>
	<tr>
		<th colspan='2'>Parameters</th>
	</tr>
</thead>
<tbody>
	<tr>
		<td>canvas: [BasePart](../../reference/engine/classes/BasePart.md)</td>
		<td>Canvas upon which the artwork was changed.</td>
	</tr>
	<tr>
		<td>spot: [Frame](../../reference/engine/classes/Frame.md)</td>
		<td>Internal [Frame](../../reference/engine/classes/Frame.md) that contains the artwork [ImageLabel](../../reference/engine/classes/ImageLabel.md).</td>
	</tr>
	<tr>
		<td>spotPosition: [Vector3](../../reference/engine/datatypes/Vector3.md)</td>
		<td>Exact position where the artwork was placed.</td>
	</tr>
	<tr>
		<td>artId: [string](../../reference/engine/libraries/string.md)</td>
		<td>Asset ID of the new artwork.</td>
	</tr>
	<tr>
		<td>ownerUserId: `number`</td>
		<td>[UserId](../../reference/engine/classes/Player.md) of the player who placed the art.</td>
	</tr>
</tbody>
</table>

```lua title="LocalScript" highlight="5-9"
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local SurfaceArt = require(ReplicatedStorage.SurfaceArt)

SurfaceArt.artChanged:Connect(function(canvas, spot, spotPosition, artId, ownerId)
	print("Art placed at:", spotPosition)
	print("Art asset ID:", artId)
	print("Art placed by:", ownerId)
end)
```

#### promptShown

Fires when a canvas interaction prompt is shown to a player. The connected function receives the canvas upon which the prompt is showing. This event can only be connected in a [LocalScript](../../reference/engine/classes/LocalScript.md).

<table size="small">
<thead>
	<tr>
		<th colspan='2'>Parameters</th>
	</tr>
</thead>
<tbody>
	<tr>
		<td>canvas: [BasePart](../../reference/engine/classes/BasePart.md)</td>
		<td>Canvas upon which the prompt is showing.</td>
	</tr>
</tbody>
</table>

```lua title="LocalScript" highlight="6-8"
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")

local SurfaceArt = require(ReplicatedStorage.SurfaceArt)

SurfaceArt.promptShown:Connect(function(canvas)
	print(Players.LocalPlayer, canvas)
end)
```

#### promptHidden

Fires when a canvas interaction prompt is hidden. The connected function receives the canvas upon which the prompt was showing. This event can only be connected in a [LocalScript](../../reference/engine/classes/LocalScript.md).

<table size="small">
<thead>
	<tr>
		<th colspan='2'>Parameters</th>
	</tr>
</thead>
<tbody>
	<tr>
		<td>canvas: [BasePart](../../reference/engine/classes/BasePart.md)</td>
		<td>Canvas upon which the prompt was showing.</td>
	</tr>
</tbody>
</table>

```lua title="LocalScript" highlight="6-8"
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")

local SurfaceArt = require(ReplicatedStorage.SurfaceArt)

SurfaceArt.promptClosed:Connect(function(canvas)
	print(Players.LocalPlayer, canvas)
end)
```

#### selectorShown

Fires when the surface art selector UI is shown to a player. This event can only be connected in a [LocalScript](../../reference/engine/classes/LocalScript.md).

```lua title="LocalScript" highlight="6-8"
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")

local SurfaceArt = require(ReplicatedStorage.SurfaceArt)

SurfaceArt.selectorShown:Connect(function()
	print(Players.LocalPlayer, "opened surface art selector")
end)
```

#### selectorHidden

Fires when the surface art selector UI is hidden for a player. This event can only be connected in a [LocalScript](../../reference/engine/classes/LocalScript.md).

```lua title="LocalScript" highlight="6-8"
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")

local SurfaceArt = require(ReplicatedStorage.SurfaceArt)

SurfaceArt.selectorHidden:Connect(function()
	print(Players.LocalPlayer, "closed surface art selector")
end)
```

Related: [Subject index](../../../Indexes/resources.md) · [Reference home](../../../INDEX.md)
