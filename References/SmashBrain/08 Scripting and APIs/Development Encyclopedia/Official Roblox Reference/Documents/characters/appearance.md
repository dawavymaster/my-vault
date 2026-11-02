---
title: Character appearance — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: characters/appearance.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/characters/appearance.md
license: CC-BY-4.0 prose; MIT code samples
---

# Character appearance

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/characters/appearance.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

Most games let players use their own Roblox avatar, although some implement an in-game customization system like the [UGC Homestore](../resources/templates.md#ugc-homestore) template. Other games make limited [modifications](appearance.md) to player avatars such as helmets, wings, or accessories that match the genre.

To create a unique game that alters the appearance of your users, you can customize the default character properties through [avatar settings](#global-avatar-settings) or a [manually modify appearance](#manually-modify-appearance).

## Global avatar settings

Studio's **File** ⟩ **Avatar Settings** allows you to quickly set several global player character properties in your game. These settings apply globally to all player character models joining your game. To modify specific characters, such as non-player character models, see [manually modify appearance](#manually-modify-appearance).

In this window, you can set various presets for clothing, accessories, body parts, collision behavior, animations and more. When editing these settings, a preview of the applied settings displays in the workspace.

For more information, see [Avatar Settings](../studio/avatar-settings.md).

## Manually modify appearance

Character models contain a [Humanoid](../reference/engine/classes/Humanoid.md) object that gives the model special characteristics, such as walking, jumping, equipping items, and interacting with the environment.

You can programmatically modify a [Humanoid](../reference/engine/classes/Humanoid.md) by updating [HumanoidDescription](../reference/engine/classes/HumanoidDescription.md). This includes player character models or non-player character models in your game.

You can adjust the following character properties in your game using [HumanoidDescription](../reference/engine/classes/HumanoidDescription.md):

<table>
<thead>
  <tr>
    <th>Character property</th>
    <th>Description</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>Scale</td>
    <td>Number values for physical traits [height](../reference/engine/classes/HumanoidDescription.md), [width](../reference/engine/classes/HumanoidDescription.md), [head](../reference/engine/classes/HumanoidDescription.md), [body type](../reference/engine/classes/HumanoidDescription.md) and [proportion](../reference/engine/classes/HumanoidDescription.md). This doesn't affect R6 body types.</td>
  </tr>
  <tr>
    <td>Accessories </td>
    <td>The asset IDs of  [accessories](../reference/engine/classes/Accessory.md) equipped by a character. </td>
  </tr>
  <tr>
    <td>Classic Clothing</td>
    <td>The asset IDs of the [Shirt](../reference/engine/classes/Shirt.md), [Pants](../reference/engine/classes/Pants.md), and [ShirtGraphic](../reference/engine/classes/ShirtGraphic.md) image textures that you can apply to the character.</td>
  </tr>
  <tr>
    <td>Body Part</td>
    <td>The asset IDs of the [Face](../reference/engine/classes/HumanoidDescription.md), [Head](../reference/engine/classes/HumanoidDescription.md), [Torso](../reference/engine/classes/HumanoidDescription.md), [RightArm](../reference/engine/classes/HumanoidDescription.md), [LeftArm](../reference/engine/classes/HumanoidDescription.md), [RightLeg](../reference/engine/classes/HumanoidDescription.md) and [LeftLeg](../reference/engine/classes/HumanoidDescription.md) parts of a character.</td>
  </tr>
  <tr>
    <td>Body Colors</td>
    <td>The [BodyColors](../reference/engine/classes/BodyColors.md) of the character's individual parts.</td>
  </tr>
  <tr>
    <td>Animations</td>
    <td>The asset IDs of [Animations](../reference/engine/classes/Animation.md) you can use on a character.</td>
  </tr>
</tbody>
</table>



Customize a character with [HumanoidDescription](../reference/engine/classes/HumanoidDescription.md) using the following steps:

1. [Create a description](#create-humanoiddescription) from the user's character, a specific Outfit ID, or from a specific User ID.
2. [Modify the description](#modify-humanoiddescription) to customize the properties that you want to apply to the [Humanoid](../reference/engine/classes/Humanoid.md) character.
3. [Apply the description](#apply-humanoiddescription) on either a single character, all player characters, or even on all spawning characters.



When updating a character's properties through [HumanoidDescription](../reference/engine/classes/HumanoidDescription.md), it is important to use an up-to-date [HumanoidDescription](../reference/engine/classes/HumanoidDescription.md) of that specific [Humanoid](../reference/engine/classes/Humanoid.md) with [Humanoid:GetAppliedDescription()](../reference/engine/classes/Humanoid.md).



### Create HumanoidDescription

You can create a new [HumanoidDescription](../reference/engine/classes/HumanoidDescription.md) instance directly within the **Explorer** hierarchy or within a [Script](../reference/engine/classes/Script.md) with the following code:

```lua title="Create new HumanoidDescription instance"
local humanoidDescription = Instance.new("HumanoidDescription")
```

In most cases, you should use an existing [HumanoidDescription](../reference/engine/classes/HumanoidDescription.md) instead of a default new [HumanoidDescription](../reference/engine/classes/HumanoidDescription.md) by referencing an existing player character, avatar outfit, or user ID.



<h4> From the player character </h4>

Use the following code sample to create a new [HumanoidDescription](../reference/engine/classes/HumanoidDescription.md) based on the player character's current properties:

```lua title="Generate a HumanoidDescription from a player character"
local humanoid = player.Character and player.Character:FindFirstChildWhichIsA("Humanoid")

local humanoidDescription = Instance.new("HumanoidDescription")

if humanoid then
	humanoidDescription = humanoid:GetAppliedDescription()
end
```

<h4> From an existing outfit </h4>

Use the following sample code to create a [HumanoidDescription](../reference/engine/classes/HumanoidDescription.md) from an outfit ID using [Players.GetHumanoidDescriptionFromOutfitID](../reference/engine/classes/Players.md):

```lua title="Generate a HumanoidDescription from an Outfit ID"
local Players = game:GetService("Players")

local outfitId = 480059254

local humanoidDescriptionFromOutfit = Players:GetHumanoidDescriptionFromOutfitId(outfitId)
```

<h4> From a specific user </h4>

Use the following sample code to create a [HumanoidDescription](../reference/engine/classes/HumanoidDescription.md) from a user ID using [Players:GetHumanoidDescriptionFromUserId()](../reference/engine/classes/Players.md):

```lua title="Generate a HumanoidDescription from a user ID"
local Players = game:GetService("Players")

local userId = 491243243

local humanoidDescriptionFromUser = Players:GetHumanoidDescriptionFromUserId(userId)
```

### Modify HumanoidDescription

To customize [HumanoidDescription](../reference/engine/classes/HumanoidDescription.md) properties, set them directly on the [HumanoidDescription](../reference/engine/classes/HumanoidDescription.md) or use a specified method before applying the [HumanoidDescription](../reference/engine/classes/HumanoidDescription.md) to a character.

The following code sample provides examples of setting the different types of [HumanoidDescription](../reference/engine/classes/HumanoidDescription.md) properties:

```lua title="Update various HumanoidDescription properties"
local humanoidDescription = Instance.new("HumanoidDescription")
humanoidDescription.HatAccessory = "2551510151,2535600138"
humanoidDescription.BodyTypeScale = 0.1
humanoidDescription.ClimbAnimation = 619521311
humanoidDescription.Face = 86487700
humanoidDescription.GraphicTShirt = 1711661
humanoidDescription.HeadColor = Color3.new(0, 1, 0)
```

<h4> Set multiple accessories </h4>

For layered or bulk accessory changes, you can use [HumanoidDescription:SetAccessories()](../reference/engine/classes/HumanoidDescription.md) to make accessory related updates. The following code sample adds a layered sweater and jacket in that order to a [HumanoidDescription](../reference/engine/classes/HumanoidDescription.md):

```lua title="Change multiple accessories at once"
local humanoidDescription = Instance.new("HumanoidDescription")
local accessoryTable = {
	{
		Order = 1,
		AssetId = 6984769289,
		AccessoryType = Enum.AccessoryType.Sweater
	},
	{
		Order = 2,
		AssetId = 6984767443,
		AccessoryType = Enum.AccessoryType.Jacket
	}
}

humanoidDescription:SetAccessories(accessoryTable, false)
```

### Apply HumanoidDescription

Apply [HumanoidDescription](../reference/engine/classes/HumanoidDescription.md) to specific [Humanoid](../reference/engine/classes/Humanoid.md) characters in your game with [Humanoid:ApplyDescription()](../reference/engine/classes/Humanoid.md) or [Humanoid.LoadCharacterWithHumanoidDescription](../reference/engine/classes/Player.md).



Changing the assets on a character while also changing [HumanoidDescription](../reference/engine/classes/HumanoidDescription.md) might lead to undefined behavior.



<h4> On a single character </h4>

[ApplyDescription()](../reference/engine/classes/Humanoid.md) can target any [Humanoid](../reference/engine/classes/Humanoid.md). Use the following code to add a new pair of sunglasses and a new torso to the player character:

```lua title = "Update HumanoidDescription for a specific player character"
local humanoid = player.Character and player.Character:FindFirstChildWhichIsA("Humanoid")
if humanoid then
	local descriptionClone = humanoid:GetAppliedDescription()
	descriptionClone.Torso = 86500008
	-- Multiple face accessory assets are allowed in a comma-separated string
	descriptionClone.FaceAccessory = descriptionClone.FaceAccessory .. ",2535420239"
	-- Apply modified "descriptionClone" to humanoid
	humanoid:ApplyDescription(descriptionClone)
end
```

<h4> On all player characters </h4>

Use the following sample code to apply a [HumanoidDescription](../reference/engine/classes/HumanoidDescription.md) to all current players in the game:

```lua title = "Update HumanoidDescription for all current player characters"
local Players = game:GetService("Players")

for _, player in Players:GetPlayers() do
	local humanoid = player.Character and player.Character:FindFirstChildWhichIsA("Humanoid")
	if humanoid then
		-- Create a HumanoidDescription
		local humanoidDescription = Instance.new("HumanoidDescription")
		humanoidDescription.HatAccessory = "2551510151,2535600138"
		humanoidDescription.BodyTypeScale = 0.1
		humanoidDescription.ClimbAnimation = 619521311
		humanoidDescription.Face = 86487700
		humanoidDescription.GraphicTShirt = 1711661
		humanoidDescription.HeadColor = Color3.new(0, 1, 0)
		humanoid:ApplyDescription(humanoidDescription)
	end
end
```

<h4> On all spawning characters </h4>

Use the following sample code to set a specific [HumanoidDescription](../reference/engine/classes/HumanoidDescription.md) for all spawning player characters:

```lua title = "Update HumanoidDescription for all spawning characters"
local Players = game:GetService("Players")

-- Stop automatic spawning so it can be done in the "PlayerAdded" callback
Players.CharacterAutoLoads = false

local function onPlayerAdded(player)
	-- Create a HumanoidDescription
	local humanoidDescription = Instance.new("HumanoidDescription")
	humanoidDescription.HatAccessory = "2551510151,2535600138"
	humanoidDescription.BodyTypeScale = 0.1
	humanoidDescription.ClimbAnimation = 619521311
	humanoidDescription.Face = 86487700
	humanoidDescription.GraphicTShirt = 1711661
	humanoidDescription.HeadColor = Color3.new(0, 1, 0)

	-- Spawn character with the HumanoidDescription
	player:LoadCharacterWithHumanoidDescription(humanoidDescription)
end

-- Connect "PlayerAdded" event to "onPlayerAdded()" function
Players.PlayerAdded:Connect(onPlayerAdded)
```

If the [HumanoidDescription](../reference/engine/classes/HumanoidDescription.md) instance was created in the **Explorer** and parented to the workspace, use the following sample code in a [Script](../reference/engine/classes/Script.md) to access the workspace instance:

```lua
local Players = game:GetService("Players")

-- Stop automatic spawning so it can be done in the "PlayerAdded" callback
Players.CharacterAutoLoads = false

local function onPlayerAdded(player)
	-- Spawn character with "workspace.StudioHumanoidDescription"
	player:LoadCharacterWithHumanoidDescription(workspace.StudioHumanoidDescription)
end

-- Connect "PlayerAdded" event to "onPlayerAdded()" function
Players.PlayerAdded:Connect(onPlayerAdded)
```

## Layered accessories on non-R15

Caged accessories, like layered accessories, use [WrapTarget](../reference/engine/classes/WrapTarget.md) and [WrapLayer](../reference/engine/classes/WrapLayer.md) to stretch and wrap over a target [Model](../reference/engine/classes/Model.md). Layered accessories can work with both standard [player characters](index.md#player-characters) and non-R15 models.

Custom implementation of layered accessories, such as a model using a unique cage UV map, cannot be uploaded and published to the Marketplace. However, you can [create custom cage meshes](../art/modeling/cage-meshes/index.md) for in-game assets like buildings, game-specific clothing, and props.

Whether you are implementing layered accessories on an [R15 rigging armature](../avatar/character-bodies/specifications.md#rigging), or using a custom rig, ensure that your accessories and bodies include the following:

- The target model, typically the body, has a [WrapTarget](../reference/engine/classes/WrapTarget.md) component on the meshes that additional models are intended to wrap around.
- The layering model, typically the clothing or accessory, has a [WrapLayer](../reference/engine/classes/WrapLayer.md) component on the meshes meant to wrap the target model.
- The **outer cage of the target model**, and the **inner and outer cage of the layering model** have matching UV maps.
  - The corresponding vertices on the target cage should have the same UVs as those vertices on the layer cage.
- If your target model is not R15, or doesn't include a [Humanoid](../reference/engine/classes/Humanoid.md), you must add a [Weld](../reference/engine/classes/Weld.md) object to the layering [MeshPart](../reference/engine/classes/MeshPart.md).
  - The [Weld](../reference/engine/classes/Weld.md) must have `Part0` and `Part1` set to link the layering MeshPart to the Part hierarchy of the Model. For example, `Part0` refers to the accessory and `Part1` refers to the parent Part.
- If your target model is both R15 and includes a [Humanoid](../reference/engine/classes/Humanoid.md), this weld is created automatically.



See the following resources for additional information on layered accessories and caging:

- [Layered accessories caging overview](../avatar/layered-accessories/index.md#cage-meshes)
- [Layered accessories caging best practices](../avatar/layered-accessories/caging-best-practices.md)
- [Layered accessories cage mesh specifications](../avatar/layered-accessories/specifications.md#cage-meshes)
- [Avatar body cage specifications](../avatar/character-bodies/specifications.md#outer-cages)

Related: [Subject index](../../Indexes/characters.md) · [Reference home](../../INDEX.md)
