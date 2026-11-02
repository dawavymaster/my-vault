---
title: Photo Booth — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: resources/modules/photo-booth.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/resources/modules/photo-booth.md
license: CC-BY-4.0 prose; MIT code samples
---

# Photo Booth

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/resources/modules/photo-booth.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

Taking a photo is a perfect way to commemorate a great game. The **PhotoBooth** [developer module](index.md) is an easy-to-use photo staging tool which lets the players strike a unique pose with a background that represents their experience.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/developer-modules/photo-booth/Showcase.mp4)


## Module usage

### Installation

To use the **PhotoBooth** module in a game:

1. From Studio's **Window** menu or **Home** tab toolbar, open the [Toolbox](../../projects/assets/toolbox.md) and select the **Creator Store** tab.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/toolbox/Creator-Store-Tab.png)

1. Make sure the **Models** sorting is selected, then click the **See&nbsp;All** button for **Categories**.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/toolbox/Creator-Store-Categories-See-All.png)

1. Locate and click the **Packages** tile.

1. Locate the **Photo Booth** module and click it, or drag-and-drop it into the 3D view.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/developer-modules/photo-booth/Toolbox-Icon.png)

1. In the [Explorer](../../studio/explorer.md) window, move the entire **PhotoBooth** model into [ReplicatedStorage](../../reference/engine/classes/ReplicatedStorage.md). Upon running the game the module will begin running.

### Position the booth

The module comes with one **PhotoBooth** model that you can position in the 3D world. This model is what players will interact with to set up a photo.

1. Locate the **PhotoBooth** mesh inside the **Workspace** folder of the module's main folder.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/developer-modules/photo-booth/Bundled-Mesh-Explorer.png)

1. Move it into the top-level **Workspace** hierarchy and position it where desired.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/developer-modules/photo-booth/Bundled-Mesh-Workspace.jpg)



	It is not required that you use the packaged mesh for triggering photo printouts. The module uses [CollectionService](../../reference/engine/classes/CollectionService.md) to locate parts tagged as `PhotoBooth` and make them operate as photo booths. If desired, the [CollectionService](../../reference/engine/classes/CollectionService.md) tag name to search for can be changed by setting a different value for `photoboothTag` in a [configure](#configure) call.



### Configuration

The module is preconfigured to work for most use cases, but it can be easily customized through the [configure](#configure) function. For example, to change the default message at the bottom of the photo:

1. In **StarterPlayerScripts**, create a new [LocalScript](../../reference/engine/classes/LocalScript.md) and rename it to **ConfigurePhotoBooth**.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/developer-modules/photo-booth/LocalScript-ConfigurePhotoBooth.png)

1. Paste the following code into the new script.

   ```lua title="LocalScript - ConfigurePhotoBooth"
   local ReplicatedStorage = game:GetService("ReplicatedStorage")

   local PhotoBooth = require(ReplicatedStorage.PhotoBooth)

   PhotoBooth.configure({
   	frameMessage = "First Photo Booth Capture!",
   })
   ```

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/developer-modules/photo-booth/Changed-Message.jpg)

### Connect to events

Every time the photo booth displays a new screen to a local client, a corresponding event is fired. These events can be connected in a [LocalScript](../../reference/engine/classes/LocalScript.md) so that you can respond with your own custom logic.

```lua title="LocalScript"
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local PhotoBooth = require(ReplicatedStorage.PhotoBooth)

PhotoBooth.countdownStarted:Connect(function()
	print("The countdown has started")
end)

PhotoBooth.printoutShown:Connect(function()
	print("The printout is showing")
end)

PhotoBooth.promptShown:Connect(function()
	print("The camera prompt is showing")
end)
```

### GUI visibility

By default, the photo booth hides all [ScreenGuis](../../reference/engine/classes/ScreenGui.md) and [CoreGuis](../../reference/engine/classes/CoreGui.md) when a photo is staged. If you want to override this auto-hiding behavior and programmatically decide which GUIs should remain visible, include the [hideOtherGuis](#hideotherguis) and [showOtherGuis](#showotherguis) callbacks and respond with your own custom logic.

```lua title="LocalScript"
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local StarterGui = game:GetService("StarterGui")

local PhotoBooth = require(ReplicatedStorage.PhotoBooth)

local player = Players.LocalPlayer
local playerGui = player:WaitForChild("PlayerGui")
local hiddenInstances = {}

-- Create a screen GUI that will not be hidden
local specialGuiInstance = Instance.new("ScreenGui")
-- Draw the screen GUI above the photo booth GUI
specialGuiInstance.DisplayOrder = 1
specialGuiInstance.Parent = playerGui
-- Set attribute on screen GUI to prevent hiding
specialGuiInstance:SetAttribute("ShowInPhotoBooth", true)
-- Add text label to the GUI
local specialLabel = Instance.new("TextLabel")
specialLabel.Size = UDim2.fromScale(1, 0.1)
specialLabel.Text = "Remains visible when taking a photo"
specialLabel.Font = Enum.Font.GothamMedium
specialLabel.TextSize = 24
specialLabel.Parent = specialGuiInstance

PhotoBooth.hideOtherGuis(function()
	-- Hide all developer-defined screen GUIs except those marked with attribute
	local instances = playerGui:GetChildren()
	for _, instance in instances do
		if instance:IsA("ScreenGui") and not instance:GetAttribute("ShowInPhotoBooth") and instance.Enabled then
			instance.Enabled = false
			table.insert(hiddenInstances, instance)
		end
	end
	-- Hide specific core GUIs
	StarterGui:SetCoreGuiEnabled(Enum.CoreGuiType.PlayerList, false)
end)

PhotoBooth.showOtherGuis(function()
	-- Show all developer-defined screen GUIs that were hidden
	for _, instance in hiddenInstances do
		instance.Enabled = true
	end
	hiddenInstances = {}
	-- Show specific core GUIs that were hidden
	StarterGui:SetCoreGuiEnabled(Enum.CoreGuiType.PlayerList, true)
end)
```

## API reference

### Functions

#### configure



configure(config: [table](https://create.roblox.com/docs/reference/engine/libraries/table.md%29)



Overrides default configuration options through the following keys/values in the `config` table. This function can only be called from a [LocalScript](../../reference/engine/classes/LocalScript.md).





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
		<td>`frameMessage`</td>
		<td>Message that is shown at the bottom of the photo. Its duration can be controlled via the `fadeUiDelay` property.</td>
		<td>"Use your device to take a screenshot and share!"</td>
	</tr>
	<tr>
		<td>`fadeUiDelay`</td>
		<td>Time to show the frame message before it fades out, in seconds. Set to a negative number to never fade.</td>
		<td>3</td>
	</tr>
	<tr>
		<td>`closeButtonImage`</td>
		<td>Image to use for the close photo button, placed overtop the `closeButtonBackgroundImage` image.</td>
		<td>"rbxassetid://7027440823"</td>
	</tr>
	<tr>
		<td>`closeButtonBackgroundImage`</td>
		<td>Background image to use for the close photo button.</td>
		<td>"rbxassetid://7027440891"</td>
	</tr>
	<tr>
		<td>`cameraLandscapePosition`</td>
		<td>Distance of the photo booth's camera, in front and upward from the character, when taking a photo in landscape mode ([Vector2](https://create.roblox.com/docs/reference/engine/datatypes/Vector2.md%29).</td>
		<td>(5, 2)</td>
	</tr>
	<tr>
		<td>`cameraPortraitPosition`</td>
		<td>Distance of the photo booth's camera, in front and upward from the character, when taking a photo in portrait mode ([Vector2](https://create.roblox.com/docs/reference/engine/datatypes/Vector2.md%29).</td>
		<td>(10, 1)</td>
	</tr>
	<tr>
		<td>`countdownFont`</td>
		<td>Font to use for the numbers in the countdown ([Font](https://create.roblox.com/docs/reference/engine/enums/Font.md%29).</td>
		<td>[GothamBlack](../../reference/engine/enums/Font.md)</td>
	</tr>
	<tr>
		<td>`countdownTextColor`</td>
		<td>Color of the numbers in the countdown ([Color3](https://create.roblox.com/docs/reference/engine/datatypes/Color3.md%29).</td>
		<td>[255, 255, 255]</td>
	</tr>
	<tr>
		<td>`printoutCharacterPosition`</td>
		<td>Position of the character on the screen when the printout is showing ([UDim2](https://create.roblox.com/docs/reference/engine/datatypes/UDim2.md%29).</td>
		<td>(0.5, 0, 0.5, 0)</td>
	</tr>
	<tr>
		<td>`printoutCharacterSize`</td>
		<td>Amount of screen space the character takes up in the printout ([UDim2](https://create.roblox.com/docs/reference/engine/datatypes/UDim2.md%29).</td>
		<td>(1, 0, 1, 0)</td>
	</tr>
	<tr>
		<td>`characterAnimation`</td>
		<td>Asset ID of the animation the character takes in the photo, paused at its starting frame.</td>
		<td>"rbxassetid://6899663224"</td>
	</tr>
	<tr>
		<td>`filterImage`</td>
		<td>Image to apply over the photo as a filter. If `nil`, a default filter that darkens the image edges will be used.</td>
		<td>`nil`</td>
	</tr>
</tbody>
</table>





### Behavior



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
		<td>`maxActivationDistance`</td>
		<td>Maximum distance, in studs, a player's character can be from the photo booth for the prompt to appear.</td>
		<td>10</td>
	</tr>
	<tr>
		<td>`countdownBeepSound`</td>
		<td>Asset ID of the [Sound](../../reference/engine/classes/Sound.md) to play for each number shown in the countdown.</td>
		<td>"rbxassetid://7743999789"</td>
	</tr>
	<tr>
		<td>`countdownFlashSound`</td>
		<td>Asset ID for the [Sound](../../reference/engine/classes/Sound.md) to play when the flash effect is shown.</td>
		<td>"rbxassetid://7744000850"</td>
	</tr>
	<tr>
		<td>`countdownSeconds`</td>
		<td>Number of seconds to count down for.</td>
		<td>3</td>
	</tr>
	<tr>
		<td>`photoboothTag`</td>
		<td>Tag used by [CollectionService](../../reference/engine/classes/CollectionService.md) to find all "booths" in the place.</td>
		<td>"PhotoBooth"</td>
	</tr>
</tbody>
</table>






```lua title="LocalScript - ConfigurePhotoBooth"
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local PhotoBooth = require(ReplicatedStorage.PhotoBooth)

PhotoBooth.configure({
	frameMessage = "What a cool pose!",
	fadeUiDelay = 5,
	maxActivationDistance = 5,
	printoutCharacterSize = UDim2.fromScale(1.5, 1.5),
})
```

#### setBackgrounds



setBackgrounds(backgrounds: [table](https://create.roblox.com/docs/reference/engine/libraries/table.md%29)



Overrides the default backgrounds provided by the photo booth. Background images should be at 16:9 aspect ratio (1024&times;576) for an optimal experience and their asset IDs should be included in the backgrounds array. 1–4&nbsp;(inclusive) backgrounds can be provided.

```lua title="LocalScript"
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local PhotoBooth = require(ReplicatedStorage.PhotoBooth)

PhotoBooth.setBackgrounds({
    "rbxassetid://7018713114",
    "rbxassetid://950538356",
})
```

### Events

#### countdownStarted

Fires when the countdown starts. This event can only be connected in a [LocalScript](../../reference/engine/classes/LocalScript.md).

```lua title="LocalScript"
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local PhotoBooth = require(ReplicatedStorage.PhotoBooth)

PhotoBooth.countdownStarted:Connect(function()
	print("The countdown has started")
end)
```

#### printoutShown

Fires when the printout is shown to the user. This event can only be connected in a [LocalScript](../../reference/engine/classes/LocalScript.md).

```lua title="LocalScript"
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local PhotoBooth = require(ReplicatedStorage.PhotoBooth)

PhotoBooth.printoutShown:Connect(function()
	print("The printout is showing")
end)
```

#### promptShown

Fires when the printout is closed and the camera button is showing again. This event can only be connected in a [LocalScript](../../reference/engine/classes/LocalScript.md).

```lua title="LocalScript"
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local PhotoBooth = require(ReplicatedStorage.PhotoBooth)

PhotoBooth.promptShown:Connect(function()
	print("The camera prompt is showing")
end)
```

### Callbacks

#### hideOtherGuis



hideOtherGuis(callback: `function`)



This callback runs immediately before the printout is displayed, letting you disable entire [ScreenGuis](../../reference/engine/classes/ScreenGui.md) or elements within them before the printout is shown. GUIs used by the photo booth have the attribute **ShowInPhotoBooth** set to **true**. See [GUI Visibility](#gui-visibility) for details and sample code.

#### showOtherGuis



showOtherGuis(callback: `function`)



This callback runs after the printout has been closed, letting you reenable entire [ScreenGuis](../../reference/engine/classes/ScreenGui.md) or elements within them. GUIs used by the photo booth have the attribute **ShowInPhotoBooth** set to **true**. See [GUI Visibility](#gui-visibility) for details and sample code.

Related: [Subject index](../../../Indexes/resources.md) · [Reference home](../../../INDEX.md)
