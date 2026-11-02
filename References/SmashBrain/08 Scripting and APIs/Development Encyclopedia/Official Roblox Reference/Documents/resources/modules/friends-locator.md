---
title: Friends Locator — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: resources/modules/friends-locator.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/resources/modules/friends-locator.md
license: CC-BY-4.0 prose; MIT code samples
---

# Friends Locator

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/resources/modules/friends-locator.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

It can be challenging to locate friends in-game. The **FriendsLocator** [developer module](index.md) lets players easily find and teleport to their friends inside a place.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/developer-modules/friends-locator/Showcase.mp4)


## Module usage

### Installation

To use the **FriendsLocator** module in a game:

1. From Studio's **Window** menu or **Home** tab toolbar, open the [Toolbox](../../projects/assets/toolbox.md) and select the **Creator Store** tab.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/toolbox/Creator-Store-Tab.png)

1. Make sure the **Models** sorting is selected, then click the **See&nbsp;All** button for **Categories**.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/toolbox/Creator-Store-Categories-See-All.png)

1. Locate and click the **Packages** tile.

1. Locate the **Friends Locator** module and click it, or drag-and-drop it into the 3D view.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/developer-modules/friends-locator/Toolbox-Icon.png)

1. In the [Explorer](../../studio/explorer.md) window, move the entire **FriendsLocator** model into [ReplicatedStorage](../../reference/engine/classes/ReplicatedStorage.md). Upon running the game the module will begin running.

### Test in Studio

To test the module in Studio, the **FriendsLocator** module must be run in a multi-client simulation, since no friends will be present in a solo playtest.

1. In **StarterPlayerScripts**, create a new [LocalScript](../../reference/engine/classes/LocalScript.md) and rename it **ConfigureFriendsLocator**.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/developer-modules/friends-locator/LocalScript-ConfigureFriendsLocator.png)

1. Paste the following code into the new **ConfigureFriendsLocator** script. The `showAllPlayers` setting within the [configure](#configure) function ensures that locators are shown for all users while testing in Studio, but not in a published place.

   ```lua title="LocalScript - ConfigureFriendsLocator"
   local RunService = game:GetService("RunService")
   local ReplicatedStorage = game:GetService("ReplicatedStorage")

   local FriendsLocator = require(ReplicatedStorage.FriendsLocator)

   FriendsLocator.configure({
   	showAllPlayers = RunService:IsStudio(), -- Allows for debugging in Studio
   })
   ```

1. From Studio's mezzanine, start a [multi-client simulation](../../studio/testing-modes.md#multi-client-simulation) with 2 clients. Three new instances of Studio will open; one simulated server and two simulated clients.

   [Upstream media: Server & Clients option in the testing modes dropdown of Studio](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/general/Mezzanine-Testing-Mode-Server-Clients.png)

1. Go into either of the **client** Studio instances, move a distance of 100 studs away from the other character, and you should see a **locator&nbsp;icon** appear over its head.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/developer-modules/friends-locator/Testing-On-Client.jpg)

   

   Due to the way user IDs are handled in Studio, avatar images will not appear on the locator icons during testing.
   


   

   By default, clicking/tapping a friends's icon will teleport your character to that character's location. If you keep this default behavior and you find that streaming pause is occurring under the [instance streaming](../../workspace/streaming/index.md) architecture, you may want to [request area streaming](../../workspace/streaming/techniques.md#proactive-streaming) around the teleport location as shown in the [clicked](#clicked) event code sample.
   


### Connect to events

The **FriendsLocator** module exposes [events](#events) so that you can introduce custom behaviors when users interact with a locator icon.

1. Make sure that you've created the **ConfigureFriendsLocator** script outlined in [testing&nbsp;in&nbsp;Studio](#test-in-studio).
2. Add lines 8 and 11-13 to the script:

   ```lua title="LocalScript - ConfigureFriendsLocator" highlight="8,11-13"
   local RunService = game:GetService("RunService")
   local ReplicatedStorage = game:GetService("ReplicatedStorage")

   local FriendsLocator = require(ReplicatedStorage.FriendsLocator)

   FriendsLocator.configure({
   	showAllPlayers = RunService:IsStudio(), -- Allows for debugging in Studio
   	teleportToFriend = false, -- Prevent teleport on icon click/tap
   })

   FriendsLocator.clicked:Connect(function(player, playerCFrame)
   	print("You clicked on locator icon for", player.DisplayName)
   end)
   ```

3. Conduct a [multi-client test](#test-in-studio) and click on another character's locator icon. Notice that your character does not teleport to that location, and the event triggers to allow for custom handling of icon clicks.

### Custom locator UI

If the default style does not fit your game, you can replace the default avatar portrait UI with your own UI.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/developer-modules/friends-locator/Custom-UI-Example.jpg)

To replace the default UI:

1. Create a new [ScreenGui](../../reference/engine/classes/ScreenGui.md) instance inside the **StarterGui** container.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/explorer/StarterGui-ScreenGui.png)

1. Create a [Frame](../../reference/engine/classes/Frame.md) instance named **FriendLocator** as a child of the new [ScreenGui](../../reference/engine/classes/ScreenGui.md), then add elements like [ImageLabels](../../reference/engine/classes/ImageLabel.md), [TextLabels](../../reference/engine/classes/TextLabel.md) to design your custom UI.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/developer-modules/friends-locator/Custom-UI-Objects-In-Frame.png)

1. When finished, **disable** the parent [ScreenGui](../../reference/engine/classes/ScreenGui.md) so that the module doesn't show the custom locator UI until needed.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/developer-modules/friends-locator/Custom-UI-ScreenGui-Disabled.png)

1. <Chip label="OPTIONAL" size="small" variant="outlined" /> If you want the friend's avatar portrait and [DisplayName](../../reference/engine/classes/Player.md) to show up somewhere in the custom UI, you can place the following instances inside the **FriendLocator** frame.

   - An [ImageLabel](../../reference/engine/classes/ImageLabel.md) of the name **Portrait**.
   - A [TextLabel](../../reference/engine/classes/TextLabel.md) of the name **DisplayName**.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/developer-modules/friends-locator/Custom-UI-Portrait-DisplayName.png)

   The module will look for these items and display the friend's avatar portrait and/or display name respectively.

## API reference

### Functions

#### configure



configure(config: [table](https://create.roblox.com/docs/reference/engine/libraries/table.md%29)



Overrides default configuration options through the following keys/values in the `config` table.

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
		<td>`alwaysOnTop`</td>
		<td>If `true`, shows locator icons on top of everything, preventing them from being blocked by 3D world objects.</td>
		<td>true</td>
	</tr>
	<tr>
		<td>`showAllPlayers`</td>
		<td>If `true`, shows locations for all players, not just friends; this can help verify the module's functionality in Studio.</td>
		<td>false</td>
	</tr>
	<tr>
		<td>`teleportToFriend`</td>
		<td>Teleports player character to the friend's location when their locator icon is clicked or tapped.</td>
		<td>true</td>
	</tr>
	<tr>
		<td>`thresholdDistance`</td>
		<td>Camera distance threshold at which locator icons appear; friends closer than this distance will not display icons.</td>
		<td>100</td>
	</tr>
	<tr>
		<td>`maxLocators`</td>
		<td>Maximum number of locator icons shown at any given time.</td>
		<td>10</td>
	</tr>
</tbody>
</table>

```lua title="LocalScript - ConfigureFriendsLocator" highlight="5-11"
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local FriendsLocator = require(ReplicatedStorage.FriendsLocator)

FriendsLocator.configure({
	alwaysOnTop = true,
	showAllPlayers = false,
	teleportToFriend = true,
	thresholdDistance = 100,
	maxLocators = 10
})
```

### Events

#### clicked

Fires when a locator icon is clicked/activated by the local player. This event can only be connected in a [LocalScript](../../reference/engine/classes/LocalScript.md).

<table size="small">
<thead>
	<tr>
		<th colspan='2'>Parameters</th>
	</tr>
</thead>
<tbody>
	<tr>
		<td>player: [Player](../../reference/engine/classes/Player.md)</td>
		<td>Player that the locator icon belongs to.</td>
	</tr>
	<tr>
		<td>playerCFrame: [CFrame](../../reference/engine/datatypes/CFrame.md)</td>
		<td>[CFrame](../../reference/engine/datatypes/CFrame.md) of the player's [Humanoid.RootPart](../../reference/engine/classes/Humanoid.md) that the locator icon belongs to.</td>
	</tr>
</tbody>
</table>

```lua title="LocalScript"
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")
local Workspace = game:GetService("Workspace")

local FriendsLocator = require(ReplicatedStorage.FriendsLocator)

local localPlayer = Players.LocalPlayer

FriendsLocator.clicked:Connect(function(player, playerCFrame)
	-- Request streaming around target location
	if Workspace.StreamingEnabled then
		local success, errorMessage = pcall(function()
			localPlayer:RequestStreamAroundAsync(playerCFrame.Position)
		end)
		if not success then
			print(errorMessage)
		end
	end

	print("You clicked on locator icon for", player.DisplayName, "at position", playerCFrame.Position)
end)
```

#### visibilityChanged

Fires when a locator icon is shown/hidden on the local player's screen. This event can only be connected in a [LocalScript](../../reference/engine/classes/LocalScript.md).

<table size="small">
<thead>
	<tr>
		<th colspan='2'>Parameters</th>
	</tr>
</thead>
<tbody>
	<tr>
		<td>player: [Player](../../reference/engine/classes/Player.md)</td>
		<td>[Player](../../reference/engine/classes/Player.md) object that the locator icon belongs to.</td>
	</tr>
	<tr>
		<td>playerCFrame:&nbsp;[CFrame](../../reference/engine/datatypes/CFrame.md)</td>
		<td>[CFrame](../../reference/engine/datatypes/CFrame.md) of the player's [Humanoid.RootPart](../../reference/engine/classes/Humanoid.md) that the locator icon belongs to.</td>
	</tr>
	<tr>
		<td>isVisible: `boolean`</td>
		<td>Whether the locator icon is currently visible on the local player's screen. Note that this will still be `true` if `alwaysOnTop` is `false` and the locator renders behind an object in the 3D world.</td>
	</tr>
</tbody>
</table>

```lua title="LocalScript" highlight="5-7"
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local FriendsLocator = require(ReplicatedStorage.FriendsLocator)

FriendsLocator.visibilityChanged:Connect(function(player, playerCFrame, isVisible)
	print("Visibility of locator icon for", player.DisplayName, ":", isVisible)
end)
```

Related: [Subject index](../../../Indexes/resources.md) · [Reference home](../../../INDEX.md)
