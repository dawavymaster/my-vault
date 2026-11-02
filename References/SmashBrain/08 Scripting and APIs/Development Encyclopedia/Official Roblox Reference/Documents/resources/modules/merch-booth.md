---
title: Merch Booth — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: resources/modules/merch-booth.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/resources/modules/merch-booth.md
license: CC-BY-4.0 prose; MIT code samples
---

# Merch Booth

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/resources/modules/merch-booth.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

The **MerchBooth** [developer module](index.md) lets you offer [avatar assets](../../avatar/rigid-accessories/index.md), [passes](../../production/monetization/passes.md), and [developer products](../../production/monetization/developer-products.md) for sale directly within your game. Players can browse items, preview assets on their own avatar, purchase items, and instantly use or equip them&nbsp;— all without leaving your game. This can help you [monetize](../../production/monetization/index.md) your game and gain revenue through the 40% affiliate fee associated with selling other creators' items.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/developer-modules/merch-booth/Showcase.mp4)




To offer assets created by third parties in the merch booth, make sure **Allow Third Party Sales** is enabled from the **Security** section of Studio's **Experience Settings** window. If this setting is disabled, you will not be able to sell UGC assets created by other users.



## Module usage

### Installation

To use the **MerchBooth** module in a game:

1. From Studio's **Window** menu or **Home** tab toolbar, open the [Toolbox](../../projects/assets/toolbox.md) and select the **Creator Store** tab.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/toolbox/Creator-Store-Tab.png)

1. Make sure the **Models** sorting is selected, then click the **See&nbsp;All** button for **Categories**.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/toolbox/Creator-Store-Categories-See-All.png)

1. Locate and click the **Packages** tile.

1. Locate the **Merch Booth** module and click it, or drag-and-drop it into the 3D view.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/developer-modules/merch-booth/Toolbox-Icon.png)

1. In the [Explorer](../../studio/explorer.md) window, move the entire **MerchBooth** model into [ReplicatedStorage](../../reference/engine/classes/ReplicatedStorage.md). Upon running the game the module will begin running.

### Configuration

The module is preconfigured to work for most use cases, but it can be easily customized through the [configure](#configure) function. For example, to create a lighter theme and disable the default **Filter** button in the upper-left area of the catalog view:

1. In **StarterPlayerScripts**, create a new [LocalScript](../../reference/engine/classes/LocalScript.md) and rename it to **ConfigureMerchBooth**.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/developer-modules/merch-booth/LocalScript-ConfigureMerchBooth.png)

1. Paste the following code into the new script.

   ```lua title="LocalScript - ConfigureMerchBooth" highlight="6-10"
   local ReplicatedStorage = game:GetService("ReplicatedStorage")

   local MerchBooth = require(ReplicatedStorage.MerchBooth)

   MerchBooth.configure({
   	backgroundColor = Color3.fromRGB(220, 210, 200),
   	textSize = 17,
   	textFont = Enum.Font.Fondamento,
   	textColor = Color3.fromRGB(20, 20, 20),
   	useFilters = false
   })
   ```

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/developer-modules/merch-booth/UI-Visual-Customization.jpg)

### Add items

What's a merch booth without merch? The following sections outline how to add [avatar assets](#avatar-assets), [passes](#passes), and [developer products](#developer-products) to your merch booth.

#### Avatar assets

Items such as [clothing and accessories](../../avatar/rigid-accessories/index.md) must be added through their **asset&nbsp;ID** located on the item's detail page in the [Avatar Shop](https://www.roblox.com/catalog).

1. Create a [Script](../../reference/engine/classes/Script.md) within **ServerScriptService** and paste in the following code.

   ```lua title="Script - Add Avatar Assets"
   local ReplicatedStorage = game:GetService("ReplicatedStorage")

   local MerchBooth = require(ReplicatedStorage.MerchBooth)

   local items = {

   }

   for _, assetId in items do
   	local success, errorMessage = pcall(function()
   		MerchBooth.addItemAsync(assetId)
   	end)
   	if not success then
   		warn(errorMessage)
   	end
   end
   ```

1. Copy item asset IDs from their [Avatar Shop](https://www.roblox.com/catalog) website URL. For example, the ID of [Roblox Baseball Cap](https://www.roblox.com/catalog/607702162/Roblox-Baseball-Cap) is **607702162**.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/developer-modules/merch-booth/Item-URL-Asset-ID.png)

1. Paste each copied ID into a comma-delimited list within the `items` table. By default, items appear in the catalog view in alphabetical order, but you can customize sorting using [setCatalogSort](#setcatalogsort).

   ```lua title="Script - Add Avatar Assets" highlight="6-10"
   local ReplicatedStorage = game:GetService("ReplicatedStorage")

   local MerchBooth = require(ReplicatedStorage.MerchBooth)

   local items = {
   	607702162, -- Roblox Baseball Cap
   	4819740796, -- Robox
   	1374269, -- Kitty Ears
   	11884330, -- Nerd Glasses
   	10476359, -- Paper Hat
   }

   for _, assetId in items do
   	local success, errorMessage = pcall(function()
   		MerchBooth.addItemAsync(assetId)
   	end)
   	if not success then
   		warn(errorMessage)
   	end
   end
   ```

   

   This example uses assets owned by the Roblox account, but a thriving marketplace of incredible community-made assets is available [here](https://www.roblox.com/catalog?Category=13&Subcategory=40).
   


#### Passes

Adding [passes](../../production/monetization/passes.md) requires pass IDs which can be located in the [Creator Dashboard](https://create.roblox.com/dashboard/creations).

1. Create a [Script](../../reference/engine/classes/Script.md) within **ServerScriptService** and paste in the following code.

   ```lua title="Script - Add Passes"
   local ReplicatedStorage = game:GetService("ReplicatedStorage")

   local MerchBooth = require(ReplicatedStorage.MerchBooth)

   local items = {

   }

   for _, assetId in items do
   	local success, errorMessage = pcall(function()
   		MerchBooth.addItemAsync(assetId)
   	end)
   	if not success then
   		warn(errorMessage)
   	end
   end
   ```

1. Navigate to the [Creator Dashboard](https://create.roblox.com/dashboard/creations) and select the game.
1. In the left column, under **Monetization**, select **Passes**.
1. Hover over a pass' thumbnail, click the **&ctdot;** button, and select **Copy Asset ID** from the context menu.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/creator-dashboard/Options-Button-Pass.png)

1. Paste each copied ID into a comma-delimited list within the `items` table **and** include [InfoType.GamePass](../../reference/engine/enums/InfoType.md) as the second parameter for [addItemAsync](#additemasync) to indicate that the items are passes. By default, items will appear in the catalog view in alphabetical order, but sorting can be customized via [setCatalogSort](#setcatalogsort).

   ```lua title="Script - Add Passes" highlight="6-7, 12"
   local ReplicatedStorage = game:GetService("ReplicatedStorage")

   local MerchBooth = require(ReplicatedStorage.MerchBooth)

   local items = {
   	4343758, -- ColdFyre Armor
   	28521575, -- Slime Shield
   }

   for _, assetId in items do
   	local success, errorMessage = pcall(function()
   		MerchBooth.addItemAsync(assetId, Enum.InfoType.GamePass)
   	end)
   	if not success then
   		warn(errorMessage)
   	end
   end
   ```

#### Developer Products

Adding [developer products](../../production/monetization/developer-products.md) requires product IDs which can be located in the [Creator Dashboard](https://create.roblox.com/dashboard/creations).

1. Create a [Script](../../reference/engine/classes/Script.md) within **ServerScriptService** and paste in the following code.

   ```lua title="Script - Add Developer Products"
   local ReplicatedStorage = game:GetService("ReplicatedStorage")

   local MerchBooth = require(ReplicatedStorage.MerchBooth)

   local items = {

   }

   for _, assetId in items do
   	local success, errorMessage = pcall(function()
   		MerchBooth.addItemAsync(assetId)
   	end)
   	if not success then
   		warn(errorMessage)
   	end
   end
   ```

1. Navigate to the [Creator Dashboard](https://create.roblox.com/dashboard/creations) and select the game.
1. In the left column, under **Monetization**, select **Developer Products**.
1. Hover over a product's thumbnail, click the **&ctdot;** button, and select **Copy Asset ID** from the context menu.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/creator-dashboard/Options-Button-Developer-Product.png)

1. Paste each copied ID into a comma-delimited list within the `items` table **and** include [InfoType.Product](../../reference/engine/enums/InfoType.md) as the second parameter for [addItemAsync](#additemasync) to indicate that the items are developer products. By default, items appear in the catalog view in alphabetical order, but you can customize sorting using [setCatalogSort](#setcatalogsort).

   ```lua title="Script - Add Developer Products" highlight="6-7, 12"
   local ReplicatedStorage = game:GetService("ReplicatedStorage")

   local MerchBooth = require(ReplicatedStorage.MerchBooth)

   local items = {
   	1236602053, -- Mana Refill
   	1257880672, -- Healing Potion
   }

   for _, assetId in items do
   	local success, errorMessage = pcall(function()
   		MerchBooth.addItemAsync(assetId, Enum.InfoType.Product)
   	end)
   	if not success then
   		warn(errorMessage)
   	end
   end
   ```

### Custom catalog button

By default, a right-side **catalog button** lets players open the booth at any time.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/developer-modules/merch-booth/UI-Catalog-Button.jpg)

In some cases, it may be useful to [remove](#togglecatalogbutton) this button and connect your own:

1. Create a new button as outlined in [Buttons](../../ui/buttons.md).
1. Create a [LocalScript](../../reference/engine/classes/LocalScript.md) as a child of the button object.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/explorer/LocalScript-In-TextButton.png)

1. Paste the following code into the new script.

   ```lua title="LocalScript - Custom Catalog Button" highlight="6, 9-11"
   local ReplicatedStorage = game:GetService("ReplicatedStorage")

   local MerchBooth = require(ReplicatedStorage.MerchBooth)

   -- Remove the default catalog button
   MerchBooth.toggleCatalogButton(false)

   -- Connect the custom button
   script.Parent.Activated:Connect(function()
   	MerchBooth.openMerchBooth()
   end)
   ```

### Shoppable regions

A helpful way to drive purchases in your game is to automatically show the merch booth when a player enters an area.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/developer-modules/merch-booth/Shoppable-Regions.mp4)


To create a shoppable region:

1. Create an [Anchored](../../reference/engine/classes/BasePart.md) block that encompasses the detection region. Make sure the block is tall enough to collide with the [PrimaryPart](../../reference/engine/classes/Model.md) of character models (**HumanoidRootPart** by default).

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/developer-modules/merch-booth/Shoppable-Region-Part.jpg)
   
Block to detect when players approach the front of the shop counter


1. Using the [Tags](../../studio/properties.md#instance-tags) section of the block's properties, apply the tag `ShopRegion` to the block so that [CollectionService](../../reference/engine/classes/CollectionService.md) detects it.

1. Set the part's [Transparency](../../reference/engine/classes/BasePart.md) to the maximum to hide it from players in the game. Also disable its [CanCollide](../../reference/engine/classes/BasePart.md) and [CanQuery](../../reference/engine/classes/BasePart.md) properties so that objects do not physically collide with it and raycasts do not detect it.

   

   

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/developer-modules/merch-booth/Shoppable-Region-Transparency.png)
   

   

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/developer-modules/merch-booth/Shoppable-Region-Collision.png)
   

   


1. Insert a new [LocalScript](../../reference/engine/classes/LocalScript.md) under **StarterPlayerScripts**.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/developer-modules/merch-booth/LocalScript-In-StarterPlayerScripts.png)

1. In the new script, paste the following code which uses the [Touched](../../reference/engine/classes/BasePart.md) and [TouchEnded](../../reference/engine/classes/BasePart.md) events to detect when characters enter/leave the region and calls [openMerchBooth](#openmerchbooth) and [closeMerchBooth](#closemerchbooth) to open/close the booth GUI.

   ```lua title="LocalScript" highlight="14, 21"
   local Players = game:GetService("Players")
   local ReplicatedStorage = game:GetService("ReplicatedStorage")
   local CollectionService = game:GetService("CollectionService")

   local MerchBooth = require(ReplicatedStorage.MerchBooth)

   -- Remove the default catalog button
   MerchBooth.toggleCatalogButton(false)

   local function setupRegion(region: BasePart)
   	region.Touched:Connect(function(otherPart)
   		local character = Players.LocalPlayer.Character
   		if character and otherPart == character.PrimaryPart then
   			MerchBooth.openMerchBooth()
   		end
   	end)

   	region.TouchEnded:Connect(function(otherPart)
   		local character = Players.LocalPlayer.Character
   		if character and otherPart == character.PrimaryPart then
   			MerchBooth.closeMerchBooth()
   		end
   	end)
   end

   -- Iterate through existing tagged shop regions
   for _, region in CollectionService:GetTagged("ShopRegion") do
   	setupRegion(region)
   end
   -- Detect when non-streamed shop regions stream in
   CollectionService:GetInstanceAddedSignal("ShopRegion"):Connect(setupRegion)
   ```

### Proximity prompts

As an alternative to the 2D catalog view, you can add **proximity prompts** over in-game objects. This encourages players to discover items in the 3D environment, preview them on their own avatar, purchase them, and instantly equip them. See [addProximityButton](#addproximitybutton) for details.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/developer-modules/merch-booth/Proximity-Prompts.mp4)




If a player has opened an item view through a proximity prompt, it automatically closes when the player moves further away from the prompt object than its activation distance. If you want to keep the booth open regardless of the player's distance from the prompt, set `closeWhenFarFromPrompt` to `false` in a [configure](#configure) call.



### Change the equip effect

By default, the merch booth shows a generic sparkle effect when a player equips an item from it. To change the effect, set `particleEmitterTemplate` to your own instance of a [ParticleEmitter](../../reference/engine/classes/ParticleEmitter.md) in a [configure](#configure) call.

```lua title="LocalScript - ConfigureMerchBooth" highlight="5-10, 13"
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local MerchBooth = require(ReplicatedStorage.MerchBooth)

local myParticleEmitter = Instance.new("ParticleEmitter")
myParticleEmitter.SpreadAngle = Vector2.new(22, 22)
myParticleEmitter.Lifetime = NumberRange.new(0.5, 1.5)
myParticleEmitter.Shape = Enum.ParticleEmitterShape.Sphere
myParticleEmitter.Transparency = NumberSequence.new(0, 1)
myParticleEmitter.RotSpeed = NumberRange.new(200, 200)

MerchBooth.configure({
	particleEmitterTemplate = myParticleEmitter
})
```

### GUI visibility

By default, the merch booth hides all [ScreenGuis](../../reference/engine/classes/ScreenGui.md) and [CoreGuis](../../reference/engine/classes/CoreGui.md) when its UI appears, including the chat, leaderboard, and others included by Roblox. If you want to disable this behavior, set `hideOtherUis` to `false` in a [configure](#configure) call.

```lua title="LocalScript - ConfigureMerchBooth" highlight="5-7"
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local MerchBooth = require(ReplicatedStorage.MerchBooth)

MerchBooth.configure({
	hideOtherUis = false
})
```

### Character movement

It can be advantageous to prevent a character from moving while they are in the merch booth. This can be done by setting `disableCharacterMovement` to `true` in a [configure](#configure) call.

```lua title="LocalScript - ConfigureMerchBooth" highlight="5-7"
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local MerchBooth = require(ReplicatedStorage.MerchBooth)

MerchBooth.configure({
	disableCharacterMovement = true
})
```

## API reference

### Types

#### Item

Items in the merch booth are represented by a dictionary with the following key-value pairs. Items can be gathered through the [getItems](#getitems) function or the [itemAdded](#itemadded) event.

<table>
<thead>
	<tr>
		<th>Key</th>
		<th>Type</th>
		<th>Description</th>
	</tr>
</thead>
<tbody>
	<tr>
		<td>`assetId`</td>
		<td>number</td>
		<td>Catalog ID of the item, as passed to [addItemAsync](#additemasync).</td>
	</tr>
	<tr>
		<td>`title`</td>
		<td>string</td>
		<td>Item title as it appears in the catalog.</td>
	</tr>
	<tr>
		<td>`price`</td>
		<td>number</td>
		<td>Item price in Robux.</td>
	</tr>
	<tr>
		<td>`description`</td>
		<td>string</td>
		<td>Item description as it appears in the catalog.</td>
	</tr>
	<tr>
		<td>`assetType`</td>
		<td>string</td>
		<td>String representing the item's accessory type.</td>
	</tr>
	<tr>
		<td>`isOwned`</td>
		<td>bool</td>
		<td>Whether the current player owns the item.</td>
	</tr>
	<tr>
		<td>`creatorName`</td>
		<td>string</td>
		<td>Item creator as shown in the catalog.</td>
	</tr>
	<tr>
		<td>`creatorType`</td>
		<td>[CreatorType](../../reference/engine/enums/CreatorType.md)</td>
		<td>Creator type for the item.</td>
	</tr>
</tbody>
</table>

### Enums

#### MerchBooth.Controls

Used along with [setControlKeyCodes](#setcontrolkeycodes) to customize the keys and gamepad buttons for interacting with the merch booth.

<table>
<thead>
	<tr>
		<th>Name</th>
		<th>Summary</th>
	</tr>
</thead>
<tbody>
	<tr>
		<td>`ProximityPrompts`</td>
		<td>Key and/or gamepad button to open the item view when [proximity prompts](#proximity-prompts) are configured.</td>
	</tr>
	<tr>
		<td>`OpenMerchBooth`</td>
		<td>Key and/or gamepad button to open the merch booth.</td>
	</tr>
	<tr>
		<td>`CloseMerchBooth`</td>
		<td>Key and/or gamepad button to close the merch booth.</td>
	</tr>
	<tr>
		<td>`Filter`</td>
		<td>Key and/or gamepad button to use the default **Filter** pulldown in the upper-left area of the catalog view.</td>
	</tr>
	<tr>
		<td>`ViewItem`</td>
		<td>Key and/or gamepad button to open a specific merch booth item view.</td>
	</tr>
</tbody>
</table>

```lua title="LocalScript" highlight="5-8"
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local MerchBooth = require(ReplicatedStorage.MerchBooth)

MerchBooth.setControlKeyCodes(MerchBooth.Controls.ProximityPrompts, {
	keyboard = Enum.KeyCode.Q,
	gamepad = Enum.KeyCode.ButtonL1
})
```

### Functions

#### configure



configure(config: [table](https://create.roblox.com/docs/reference/engine/libraries/table.md%29)



Overrides default client-side configuration options through the following keys/values in the `config` table. This function can only be called from a [LocalScript](../../reference/engine/classes/LocalScript.md).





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
		<td>`backgroundColor`</td>
		<td>Main background color of the window ([Color3](https://create.roblox.com/docs/reference/engine/datatypes/Color3.md%29).</td>
		<td>[0, 0, 0]</td>
	</tr>
	<tr>
		<td>`cornerRadius`</td>
		<td>Corner radius for the main window ([UDim](https://create.roblox.com/docs/reference/engine/datatypes/UDim.md%29).</td>
		<td>(0, 16)</td>
	</tr>
	<tr>
		<td>`cornerRadiusSmall`</td>
		<td>Corner radius for elements inside the window ([UDim](https://create.roblox.com/docs/reference/engine/datatypes/UDim.md%29).</td>
		<td>(0, 8)</td>
	</tr>
	<tr>
		<td>`textFont`</td>
		<td>Font of "main text" such as prices, descriptions, and other general info ([Font](https://create.roblox.com/docs/reference/engine/enums/Font.md%29).</td>
		<td>[Gotham](../../reference/engine/enums/Font.md)</td>
	</tr>
	<tr>
		<td>`textSize`</td>
		<td>Size of the main text.</td>
		<td>14</td>
	</tr>
	<tr>
		<td>`textColor`</td>
		<td>Color of the main text ([Color3](https://create.roblox.com/docs/reference/engine/datatypes/Color3.md%29).</td>
		<td>[255,&nbsp;255,&nbsp;255]</td>
	</tr>
	<tr>
		<td>`secondaryTextColor`</td>
		<td>Color used for some variations of the main text ([Color3](https://create.roblox.com/docs/reference/engine/datatypes/Color3.md%29).</td>
		<td>[153, 153, 158]</td>
	</tr>
	<tr>
		<td>`headerFont`</td>
		<td>Font of the header text used for the window title ([Font](https://create.roblox.com/docs/reference/engine/enums/Font.md%29).</td>
		<td>[GothamMedium](../../reference/engine/enums/Font.md)</td>
	</tr>
	<tr>
		<td>`headerTextSize`</td>
		<td>Size of the header text used for the window title.</td>
		<td>18</td>
	</tr>
	<tr>
		<td>`titleFont`</td>
		<td>Font of the title text used for item names on the item detail page ([Font](https://create.roblox.com/docs/reference/engine/enums/Font.md%29).</td>
		<td>[GothamBold](../../reference/engine/enums/Font.md)</td>
	</tr>
	<tr>
		<td>`titleTextSize`</td>
		<td>Size of the title text used for item names on the item detail page.</td>
		<td>28</td>
	</tr>
	<tr>
		<td>`buttonColor`</td>
		<td>Background color for larger buttons in a clickable state, such as the main purchase button in item view ([Color3](https://create.roblox.com/docs/reference/engine/datatypes/Color3.md%29).</td>
		<td>[255, 255, 255]</td>
	</tr>
	<tr>
		<td>`buttonTextColor`</td>
		<td>Text color for larger buttons in a clickable state, such as the main purchase button in item view ([Color3](https://create.roblox.com/docs/reference/engine/datatypes/Color3.md%29).</td>
		<td>[0, 0, 0]</td>
	</tr>
	<tr>
		<td>`secondaryButtonColor`</td>
		<td>Background color for smaller buttons such as the price buttons in catalog view or the **Try&nbsp;On** button ([Color3](https://create.roblox.com/docs/reference/engine/datatypes/Color3.md%29).</td>
		<td>[34, 34, 34]</td>
	</tr>
	<tr>
		<td>`secondaryButtonTextColor`</td>
		<td>Text color for smaller buttons such as the price buttons in catalog view or the **Try&nbsp;On** button ([Color3](https://create.roblox.com/docs/reference/engine/datatypes/Color3.md%29).</td>
		<td>[255, 255, 255]</td>
	</tr>
	<tr>
		<td>`inactiveButtonColor`</td>
		<td>Background color for all buttons in an un-clickable state ([Color3](https://create.roblox.com/docs/reference/engine/datatypes/Color3.md%29).</td>
		<td>[153, 153, 158]</td>
	</tr>
	<tr>
		<td>`inactiveButtonTextColor`</td>
		<td>Text color for all buttons in an un-clickable state ([Color3](https://create.roblox.com/docs/reference/engine/datatypes/Color3.md%29).</td>
		<td>[255, 255, 255]</td>
	</tr>
	<tr>
		<td>`particleEmitterTemplate`</td>
		<td>Optional custom [ParticleEmitter](../../reference/engine/classes/ParticleEmitter.md) instance that appears and plays on equip.</td>
		<td></td>
	</tr>
</tbody>
</table>





### Proximity Prompts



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
		<td>`proximityButtonActivationDistance`</td>
		<td>Maximum distance a player's character can be from the [prompt](#proximity-prompts) adornee for the prompt to appear.</td>
		<td>10</td>
	</tr>
	<tr>
		<td>`proximityButtonExclusivity`</td>
		<td>[ProximityPromptExclusivity](../../reference/engine/enums/ProximityPromptExclusivity.md) specifying which prompts can be shown at the same time.</td>
		<td>[OnePerButton](../../reference/engine/enums/ProximityPromptExclusivity.md)</td>
	</tr>
	<tr>
		<td>`proximityButtonOffset`</td>
		<td>Pixel offset applied to the prompt's UI ([Vector2](https://create.roblox.com/docs/reference/engine/datatypes/Vector2.md%29).</td>
		<td>(0, 0)</td>
	</tr>
	<tr>
		<td>`proximityButtonPulseCount`</td>
		<td>How many "pulses" occur around proximity buttons before stopping.</td>
		<td>3</td>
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
		<td>`useFilters`</td>
		<td>Toggles on/off the **Filter** button shown in the catalog.</td>
		<td>true</td>
	</tr>
	<tr>
		<td>`disableCharacterMovement`</td>
		<td>If `true`, prevents character from moving while the merch booth is open.</td>
		<td>false</td>
	</tr>
	<tr>
		<td>`hideOtherUis`</td>
		<td>If `true`, the merch booth hides all [ScreenGuis](../../reference/engine/classes/ScreenGui.md) and [CoreGuis](../../reference/engine/classes/CoreGui.md) when its UI appears.</td>
		<td>true</td>
	</tr>
	<tr>
		<td>`closeWhenFarFromPrompt`</td>
		<td>If `true` **and** if the player has opened an item view through a proximity prompt, the merch booth will automatically close when the player moves further away from the prompt object than its activation distance.</td>
		<td>true</td>
	</tr>
</tbody>
</table>






```lua title="LocalScript"
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local MerchBooth = require(ReplicatedStorage.MerchBooth)

MerchBooth.configure({
	backgroundColor = Color3.fromRGB(255, 255, 255),
	textSize = 16,
	textFont = Enum.Font.Roboto,
	textColor = Color3.fromRGB(20, 20, 20),
	hideOtherUis = false,
})
```

#### addItemAsync



addItemAsync(assetId: `number`, productType: [InfoType](../../reference/engine/enums/InfoType.md), hideFromCatalog: `boolean`)



Asynchronously adds an item to the merch booth so that it's eligible for purchase in the game. `assetId` is the item's asset ID, `productType` is the item's [InfoType](../../reference/engine/enums/InfoType.md) enum, and `hideFromCatalog` can be used to hide the item in the catalog view.

See [Adding Items](#add-items) for details, as usage varies slightly for **assets** versus **game passes** or **developer products**.



  This function can only be called from a [Script](../../reference/engine/classes/Script.md) and it performs an asynchronous network call that may occasionally fail. As shown below, it's recommended that it be wrapped in `LuaGlobals.pcall()` to catch and handle errors.



```lua title="Script - Add Avatar Assets" highlight="6-10, 15"
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local MerchBooth = require(ReplicatedStorage.MerchBooth)

local items = {
	607702162, -- Roblox Baseball Cap
	4819740796, -- Robox
	1374269, -- Kitty Ears
	11884330, -- Nerd Glasses
	10476359, -- Paper Hat
}

for _, assetId in items do
	local success, errorMessage = pcall(function()
		MerchBooth.addItemAsync(assetId)
	end)
	if not success then
		warn(errorMessage)
	end
end
```

```lua title="Script - Add Passes" highlight="6-7, 12"
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local MerchBooth = require(ReplicatedStorage.MerchBooth)

local items = {
	4343758, -- ColdFyre Armor
	28521575, -- Slime Shield
}

for _, assetId in items do
	local success, errorMessage = pcall(function()
		MerchBooth.addItemAsync(assetId, Enum.InfoType.GamePass)
	end)
	if not success then
		warn(errorMessage)
	end
end
```

```lua title="Script - Add Developer Products" highlight="6-7, 12"
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local MerchBooth = require(ReplicatedStorage.MerchBooth)

local items = {
	1236602053, -- Mana Refill
	1257880672, -- Healing Potion
}

for _, assetId in items do
	local success, errorMessage = pcall(function()
		MerchBooth.addItemAsync(assetId, Enum.InfoType.Product)
	end)
	if not success then
		warn(errorMessage)
	end
end
```

#### getItems



getItems(): [table](../../reference/engine/libraries/table.md)



Returns a dictionary representing all of the currently registered items. Each key is an item's asset ID as a string, and each key's value is an [Item](#item). This function can only be called from a [Script](../../reference/engine/classes/Script.md).

```lua title="Script" highlight="9-10"
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local MerchBooth = require(ReplicatedStorage.MerchBooth)

local success, errorMessage = pcall(function()
	MerchBooth.addItemAsync(4819740796)
end)
if success then
	local items = MerchBooth.getItems()
	print(items)
end
```

#### removeItem



removeItem(assetId: `number`)



Unregisters an item previously added with [addItemAsync](#additemasync), removing its tile in the catalog view and any [proximity prompts](#proximity-prompts) assigned to it. This function can only be called from a [Script](../../reference/engine/classes/Script.md).

```lua title="Script" highlight="6, 11"
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local MerchBooth = require(ReplicatedStorage.MerchBooth)

local success, errorMessage = pcall(function()
	MerchBooth.addItemAsync(4819740796)
end)
if success then
	-- After some time, remove the item
	task.wait(5)
	MerchBooth.removeItem(4819740796)
end
```

#### addProximityButton



addProximityButton(adornee: [BasePart](https://create.roblox.com/docs/reference/engine/classes/reference/engine/classes/reference/engine/classes/Attachment), assetId: `number`)



Adds a [proximity prompt](#proximity-prompts) over the given `adornee` that will trigger the display of an item's purchase view, given its asset ID. This can be used as an alternative to the 2D catalog view, encouraging players to discover items in the 3D environment.

Note that an item must be added via [addItemAsync](#additemasync) before a proximity button can be assigned to it. See also [removeProximityButton](#removeproximitybutton) to remove the proximity prompt from an object.



When implementing proximity prompts, you may want to [remove the catalog button](#togglecatalogbutton) to eliminate its usage in opening the booth.



```lua title="Script" highlight="6, 11"
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Workspace = game:GetService("Workspace")

local MerchBooth = require(ReplicatedStorage.MerchBooth)

local success, errorMessage = pcall(function()
	MerchBooth.addItemAsync(4819740796)
end)
if success then
	local item = Workspace:FindFirstChild("Robox")
	if item then
		MerchBooth.addProximityButton(item, 4819740796)
	end
end
```

#### removeProximityButton



removeProximityButton(adornee: [BasePart](https://create.roblox.com/docs/reference/engine/classes/reference/engine/classes/reference/engine/classes/Attachment.md%29)



Removes a [proximity prompt](#proximity-prompts) generated through [addProximityButton](#addproximitybutton). This function can only be called from a [Script](../../reference/engine/classes/Script.md).

```lua title="Script" highlight="11, 16"
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Workspace = game:GetService("Workspace")

local MerchBooth = require(ReplicatedStorage.MerchBooth)

local success, errorMessage = pcall(function()
	MerchBooth.addItemAsync(4819740796)
end)
if success then
	local item = Workspace:FindFirstChild("Robox")
	if item then
		MerchBooth.addProximityButton(item, 4819740796)
	end

	-- After some time, remove the prompt
	task.wait(5)
	MerchBooth.removeProximityButton(item)
end
```

#### setCatalogSort



setCatalogSort(sortFunction: `function`): `boolean`



Sets the sorting function `sortFunction` to be used in the catalog view. The provided sorting function can use logic based on [Item](#item) info such as `price` or `title`. This function can only be called from a [LocalScript](../../reference/engine/classes/LocalScript.md).

Here are some examples for sorting the catalog:

```lua title="Price Low-to-High" highlight="5-7"
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local MerchBooth = require(ReplicatedStorage.MerchBooth)

MerchBooth.setCatalogSort(function(a, b)
	return a.price < b.price
end)
```

```lua title="Price High-to-Low" highlight="5-7"
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local MerchBooth = require(ReplicatedStorage.MerchBooth)

MerchBooth.setCatalogSort(function(a, b)
	return a.price > b.price
end)
```

```lua title="Price Low-to-High & Alphabetical" highlight="5-7"
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local MerchBooth = require(ReplicatedStorage.MerchBooth)

MerchBooth.setCatalogSort(function(a, b)
	return if a.price == b.price then a.title < b.title else a.price < b.price
end)
```

#### setControlKeyCodes



setControlKeyCodes(control: [MerchBooth.Controls](#merchboothcontrols), keyCodes: [table](https://create.roblox.com/docs/reference/engine/libraries/table.md%29)



Configures the key and button values for interactions with the merch booth. The first parameter must be a [MerchBooth.Controls](#merchboothcontrols) enum and the second parameter a table containing the keys `keyboard` and/or `gamepad` with corresponding [KeyCode](../../reference/engine/enums/KeyCode.md) enums.

<table>
<thead>
	<tr>
		<th>Enum (`control`)</th>
		<th>Default `keyCodes` Keys/Values</th>
	</tr>
</thead>
<tbody>
	<tr>
		<td>`MerchBooth.Controls.ProximityPrompts`</td>
<td>`keyboard = Enum.KeyCode.E`
`gamepad = Enum.KeyCode.ButtonY`</td>
	</tr>
	<tr>
		<td>`MerchBooth.Controls.OpenMerchBooth`</td>
		<td>`gamepad = Enum.KeyCode.ButtonY`</td>
	</tr>
	<tr>
		<td>`MerchBooth.Controls.CloseMerchBooth`</td>
		<td>`gamepad = Enum.KeyCode.ButtonB`</td>
	</tr>
	<tr>
		<td>`MerchBooth.Controls.Filter`</td>
		<td>`gamepad = Enum.KeyCode.ButtonX`</td>
	</tr>
	<tr>
		<td>`MerchBooth.Controls.ViewItem`</td>
		<td>`gamepad = Enum.KeyCode.ButtonA`</td>
	</tr>
</tbody>
</table>

```lua title="LocalScript" highlight="5-8"
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local MerchBooth = require(ReplicatedStorage.MerchBooth)

MerchBooth.setControlKeyCodes(MerchBooth.Controls.ProximityPrompts, {
	keyboard = Enum.KeyCode.Q,
	gamepad = Enum.KeyCode.ButtonL1,
})
```

#### openMerchBooth



openMerchBooth()



Opens the merch booth window (if closed) and navigates to the catalog view. This function can only be called from a [LocalScript](../../reference/engine/classes/LocalScript.md).

```lua title="LocalScript" highlight="12"
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local MerchBooth = require(ReplicatedStorage.MerchBooth)

local success, errorMessage = pcall(function()
	MerchBooth.addItemAsync(assetId)
end)
if not success then
	warn(errorMessage)
end

MerchBooth.openMerchBooth()
```

#### openItemView



openItemView(itemId: `number`)



Navigates to the single item view of the given `itemId`, opening the merch booth window if it is currently closed. This function can only be called from a [LocalScript](../../reference/engine/classes/LocalScript.md).

```lua title="LocalScript" highlight="6, 9"
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local MerchBooth = require(ReplicatedStorage.MerchBooth)

local success, errorMessage = pcall(function()
	MerchBooth.addItemAsync(4819740796)
end)
if success then
	MerchBooth.openItemView(4819740796)
end
```

#### toggleCatalogButton



toggleCatalogButton(enabled: `boolean`)



Toggles on/off the catalog button on the right side of the screen. This is useful when implementing a [custom button](#custom-catalog-button) or limiting the merch booth's appearance to [regions](#shoppable-regions) or [proximity prompts](#proximity-prompts). Can only be called from a [LocalScript](../../reference/engine/classes/LocalScript.md).

```lua title="LocalScript" highlight="5"
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local MerchBooth = require(ReplicatedStorage.MerchBooth)

MerchBooth.toggleCatalogButton(false)
```

#### isMerchBoothOpen



isMerchBoothOpen(): `Tuple`



Returns `true` if either the catalog or the item view is open. If the item view is open, the item's asset ID is returned as the second value. This function can only be called from a [LocalScript](../../reference/engine/classes/LocalScript.md).

```lua title="LocalScript" highlight="11-12"
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local MerchBooth = require(ReplicatedStorage.MerchBooth)

local success, errorMessage = pcall(function()
	MerchBooth.addItemAsync(4819740796)
end)
if success then
	MerchBooth.openItemView(4819740796)

	local isOpen, itemId = MerchBooth.isMerchBoothOpen()
	print(isOpen, itemId)
end
```

#### closeMerchBooth



closeMerchBooth()



Closes the merch booth window. This function can only be called from a [LocalScript](../../reference/engine/classes/LocalScript.md).

```lua title="LocalScript" highlight="5"
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local MerchBooth = require(ReplicatedStorage.MerchBooth)

MerchBooth.closeMerchBooth()
```

#### isMerchBoothEnabled



isMerchBoothEnabled(): `boolean`



This function may be used in tandem with [setEnabled](#setenabled) to check whether the merch booth is currently enabled or not. Can only be called from a [LocalScript](../../reference/engine/classes/LocalScript.md).

#### setEnabled



setEnabled(enabled: `boolean`)



Sets whether the entire merch booth is enabled or not. When disabled, this function removes the entire UI, including [proximity prompts](#proximity-prompts), and disconnects all [events](#events). This function can only be called from a [LocalScript](../../reference/engine/classes/LocalScript.md).

```lua title="LocalScript" highlight="7"
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local MerchBooth = require(ReplicatedStorage.MerchBooth)

local isEnabled = MerchBooth.isMerchBoothEnabled()
if isEnabled then
	MerchBooth.setEnabled(false)
end
```

### Events

#### itemAdded

Fires when an item is added through [addItemAsync](#additemasync). This event can only be connected in a [Script](../../reference/engine/classes/Script.md).

<table size="small">
<thead>
	<tr>
		<th colspan='2'>Parameters</th>
	</tr>
</thead>
<tbody>
	<tr>
		<td>assetId: `number`</td>
		<td>Item asset ID.</td>
	</tr>
	<tr>
		<td>itemInfo: [table](../../reference/engine/libraries/table.md)</td>
		<td>Dictionary of [Item](#item) info such as `price` or `title`.</td>
	</tr>
</tbody>
</table>

```lua title="Script" highlight="5-8"
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local MerchBooth = require(ReplicatedStorage.MerchBooth)

MerchBooth.itemAdded:Connect(function(assetId, itemInfo)
	print("Item added with asset ID of", assetId)
	print(itemInfo)
end)
```

#### itemRemoved

Fires when an item is removed through [removeItem](#removeitem). This event can only be connected in a [Script](../../reference/engine/classes/Script.md).

<table size="small">
<thead>
	<tr>
		<th colspan='2'>Parameters</th>
	</tr>
</thead>
<tbody>
	<tr>
		<td>assetId: `number`</td>
		<td>Item asset ID.</td>
	</tr>
</tbody>
</table>

```lua title="Script" highlight="5-7"
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local MerchBooth = require(ReplicatedStorage.MerchBooth)

MerchBooth.itemRemoved:Connect(function(assetId)
	print("Item removed with asset ID of", assetId)
end)
```

#### merchBoothOpened

Fires when either the catalog **or** item detail view are opened.

```lua title="LocalScript" highlight="5-7"
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local MerchBooth = require(ReplicatedStorage.MerchBooth)

MerchBooth.merchBoothOpened:Connect(function()
	print("Booth view opened")
end)
```

#### merchBoothClosed

Fires when either the catalog **or** item detail view are closed.

```lua title="LocalScript" highlight="5-7"
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local MerchBooth = require(ReplicatedStorage.MerchBooth)

MerchBooth.merchBoothClosed:Connect(function()
	print("Booth view closed")
end)
```

#### catalogViewOpened

Fires when the catalog view is opened.

```lua title="LocalScript" highlight="5-7"
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local MerchBooth = require(ReplicatedStorage.MerchBooth)

MerchBooth.catalogViewOpened:Connect(function()
	print("Catalog view opened")
end)
```

#### catalogViewClosed

Fires when the catalog view is closed.

```lua title="LocalScript" highlight="5-7"
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local MerchBooth = require(ReplicatedStorage.MerchBooth)

MerchBooth.catalogViewClosed:Connect(function()
	print("Catalog view closed")
end)
```

#### itemViewOpened

Fires when the item detail view is opened.

```lua title="LocalScript" highlight="5-7"
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local MerchBooth = require(ReplicatedStorage.MerchBooth)

MerchBooth.itemViewOpened:Connect(function()
	print("Item view opened")
end)
```

#### itemViewClosed

Fires when the item detail view is closed.

```lua title="LocalScript" highlight="5-7"
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local MerchBooth = require(ReplicatedStorage.MerchBooth)

MerchBooth.itemViewClosed:Connect(function()
	print("Item view closed")
end)
```

Related: [Subject index](../../../Indexes/resources.md) · [Reference home](../../../INDEX.md)
