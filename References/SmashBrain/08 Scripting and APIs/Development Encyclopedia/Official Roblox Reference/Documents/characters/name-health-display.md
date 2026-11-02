---
title: Character name/health display — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: characters/name-health-display.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/characters/name-health-display.md
license: CC-BY-4.0 prose; MIT code samples
---

# Character name/health display

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/characters/name-health-display.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

The [Humanoid](../reference/engine/classes/Humanoid.md) instance is used to create character models, both for user avatars and NPCs. When a [Humanoid](../reference/engine/classes/Humanoid.md) is present inside a [Model](../reference/engine/classes/Model.md) that contains a part named **Head**, Roblox displays a name and/or health bar above that part.

[Upstream media: Character display information above an in-game avatar](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/name-health-display/Display-Indicated.jpg)

Through various [Humanoid](../reference/engine/classes/Humanoid.md) properties, you can modify the following:

- The [distance](#display-distance-type) from which users can see the name/health of other humanoids in relation to their own character's humanoid.
- The [display name](#override-display-names) which shows over a humanoid.
- Whether a humanoid's [health bar](#health-display-type) always appears, never appears, or only appears when the humanoid is damaged.
- Whether names and health bars are [occluded](#occlusion) (hidden) when line-of-sight between the camera and another humanoid is blocked.



As noted in the introduction, character name/health display requires that the [Humanoid](../reference/engine/classes/Humanoid.md) instance is inside a [Model](../reference/engine/classes/Model.md) and that the model contains a [BasePart](../reference/engine/classes/BasePart.md) named **Head**. Both objects must also be at the same level in the model's hierarchy.



## Display properties

### Display distance type

The [Humanoid.DisplayDistanceType](../reference/engine/classes/Humanoid.md) property sets how users see the name/health of other characters in relation to their own character.

#### Viewer

When a humanoid's [DisplayDistanceType](../reference/engine/classes/Humanoid.md) is set to [HumanoidDisplayDistanceType.Viewer](../reference/engine/enums/HumanoidDisplayDistanceType.md), it sees the name/health of other humanoids within range of its own [NameDisplayDistance](../reference/engine/classes/Humanoid.md) and [HealthDisplayDistance](../reference/engine/classes/Humanoid.md). You can consider this the lowest priority since it is not taken into account for other humanoids configured as [subject](#subject) or [none](#none).

In the following scenario, the user's character (**Viewer**) has a larger [NameDisplayDistance](../reference/engine/classes/Humanoid.md) than [HealthDisplayDistance](../reference/engine/classes/Humanoid.md), as indicated by the circles. As a result, the user sees character names for both **Watchman** and **Octavia**, but only sees a health bar for **Watchman**.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/name-health-display/DisplayDistanceType-Viewer.jpg)

#### Subject

When a humanoid's [DisplayDistanceType](../reference/engine/classes/Humanoid.md) is set to [HumanoidDisplayDistanceType.Subject](../reference/engine/enums/HumanoidDisplayDistanceType.md), it takes **full&nbsp;control** over its own name and health display through its [NameDisplayDistance](../reference/engine/classes/Humanoid.md) and [HealthDisplayDistance](../reference/engine/classes/Humanoid.md) values. Effectively, other humanoids will only see the subject's name/health within those distances from the **subject** humanoid.

In the following scenario, both **Watchman** and **Octavia** are set to **Subject** and their [NameDisplayDistance](../reference/engine/classes/Humanoid.md) ranges are indicated by the circles. Only the name **Octavia** is seen by the user whose character is standing inside her range but outside the **Watchman** humanoid's range.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/name-health-display/DisplayDistanceType-Subject.jpg)

#### None

When a humanoid's [DisplayDistanceType](../reference/engine/classes/Humanoid.md) is set to [HumanoidDisplayDistanceType.None](../reference/engine/enums/HumanoidDisplayDistanceType.md), its name and health bar do not appear under any circumstances. In the following scenario, both **Watchman** and **Octavia** are set to **None**, so the other character does not see their name or health even when in range.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/name-health-display/DisplayDistanceType-None.jpg)

### Health display type

The [Humanoid.HealthDisplayType](../reference/engine/classes/Humanoid.md) property provides further control over the character's health bar visibility. The bar reflects the humanoid's [Health](../reference/engine/classes/Humanoid.md) as a factor of its [MaxHealth](../reference/engine/classes/Humanoid.md) and it changes color from green to yellow to red as the humanoid's health decreases.

#### AlwaysOn

When a humanoid's [HealthDisplayType](../reference/engine/classes/Humanoid.md) is set to [HumanoidHealthDisplayType.AlwaysOn](../reference/engine/enums/HumanoidHealthDisplayType.md), its health bar always appears.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/name-health-display/HealthDisplayType-AlwaysOn.jpg)

#### DisplayWhenDamaged

A humanoid with [HealthDisplayType](../reference/engine/classes/Humanoid.md) set to [HumanoidHealthDisplayType.DisplayWhenDamaged](../reference/engine/enums/HumanoidHealthDisplayType.md) only shows a health bar when its [Health](../reference/engine/classes/Humanoid.md) is less than its [MaxHealth](../reference/engine/classes/Humanoid.md). In the following scenario, **Watchman** has full health and does not display a health bar, but **Octavia** is damaged by 50% and displays a yellow health bar.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/name-health-display/HealthDisplayType-DisplayWhenDamaged.jpg)

#### AlwaysOff

When a humanoid's [HealthDisplayType](../reference/engine/classes/Humanoid.md) is set to [HumanoidHealthDisplayType.AlwaysOff](../reference/engine/enums/HumanoidHealthDisplayType.md), its health bar never appears under any circumstances.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/name-health-display/HealthDisplayType-AlwaysOff.jpg)

### Occlusion

Occlusion (hiding) of humanoid names behind walls or other objects is controlled by the character's [Humanoid.NameOcclusion](../reference/engine/classes/Humanoid.md) property.



Occlusion does not occur if the occluding object's [Transparency](../reference/engine/classes/BasePart.md) is higher than&nbsp;0.99. Occlusion also does not occur when a humanoid is hidden behind a [Model](../reference/engine/classes/Model.md) containing a [Humanoid](../reference/engine/classes/Humanoid.md), such as another user's avatar character.



#### NoOcclusion

When a humanoid is hidden behind a visible object and its [NameOcclusion](../reference/engine/classes/Humanoid.md) is set to [NameOcclusion.NoOcclusion](../reference/engine/enums/NameOcclusion.md), its name and health are never occluded from viewing humanoids.

In the following scenario, both **Watchman** and **Octavia** are set to **NoOcclusion**. Although both are sufficiently hidden behind stone columns, the viewing humanoid still sees their name/health displays.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/name-health-display/NameOcclusion-NoOcclusion.jpg)

#### OccludeAll

When a humanoid is hidden behind a visible object and its [NameOcclusion](../reference/engine/classes/Humanoid.md) is set to [NameOcclusion.OccludeAll](../reference/engine/enums/NameOcclusion.md), its name and health are always occluded from viewing humanoids.

In the following scenario, both **Watchman** and **Octavia** are sufficiently hidden behind stone columns. **Watchman** is set to **OccludeAll**, so its name and health are hidden from the viewing humanoid. **Octavia**, however, is set to [NoOcclusion](#noocclusion) and her name/health remains visible to the viewing humanoid.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/name-health-display/NameOcclusion-OccludeAll.jpg)

#### EnemyOcclusion

When a humanoid is hidden behind a visible object and its [NameOcclusion](../reference/engine/classes/Humanoid.md) is set to [NameOcclusion.EnemyOcclusion](../reference/engine/enums/NameOcclusion.md), its name and health are only occluded from enemy humanoids (players on a different [Team](https://create.roblox.com/docs/reference/engine/classes/Team.md%29).

In the following scenario, both **Watchman** and **Octavia** are sufficiently hidden behind stone columns, and both are set to **EnemyOcclusion**. The viewing humanoid and **Watchman** are on the same [Team](../reference/engine/classes/Team.md), so name/health occlusion does not occur. However, the name and health of **Octavia**, on the opposing team, are occluded.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/name-health-display/NameOcclusion-EnemyOcclusion.jpg)

## Modify character displays

### User avatars

To modify the name or health display for every incoming avatar in a game, connect the [Players.PlayerAdded](../reference/engine/classes/Players.md) and [Player.CharacterAdded](../reference/engine/classes/Player.md) events in a [Script](../reference/engine/classes/Script.md) and set [display properties](#display-properties) on the character's [Humanoid](../reference/engine/classes/Humanoid.md).

```lua title="Script - Global Customization" highlight="3,4,8,10,12,14,19"
local Players = game:GetService("Players")

local function onPlayerAdded(player)
	player.CharacterAdded:Connect(function(character)
		local humanoid = character:FindFirstChildWhichIsA("Humanoid")
		if humanoid then
			-- Give each humanoid full control over its name/health display distance
			humanoid.DisplayDistanceType = Enum.HumanoidDisplayDistanceType.Subject
			-- Set name display distance to 20 studs
			humanoid.NameDisplayDistance = 20
			-- Set health bar display distance to 15 studs
			humanoid.HealthDisplayDistance = 15
			-- Only show health bar when humanoid is damaged
			humanoid.HealthDisplayType = Enum.HumanoidHealthDisplayType.DisplayWhenDamaged
		end
	end)
end

Players.PlayerAdded:Connect(onPlayerAdded)
```

You can also customize properties based on a player's [Team](../reference/engine/classes/Team.md), such as setting all "guard" players to a generic name, and hiding the names of all "ninja" players.

<span id="team-customization-script"></span>

```lua title="Script - Team Customization" highlight="9,12"
local Players = game:GetService("Players")

local function onPlayerAdded(player)
	player.CharacterAdded:Connect(function(character)
		local humanoid = character:FindFirstChildWhichIsA("Humanoid")
		if humanoid then
			-- Set the name of all guards to generic "Guard"
			if player.Team.Name == "Guards" then
				humanoid.DisplayName = "Guard"
			-- Hide the name for all ninjas
			elseif player.Team.Name == "Ninjas" then
				humanoid.DisplayDistanceType = Enum.HumanoidDisplayDistanceType.None
			end
		end
	end)
end

Players.PlayerAdded:Connect(onPlayerAdded)
```



When a player is assigned to a [Team](../reference/engine/classes/Team.md), their character's name appears in the same color as the team's [TeamColor](../reference/engine/classes/Team.md). This helps identify teammates and opposing players in team-based experiences.



### NPC characters

For NPC characters already placed in the 3D world, you can edit name/health directly on the [Humanoid](../reference/engine/classes/Humanoid.md) object in the [Properties](../studio/properties.md) window.

<GridContainer numColumns="2">
  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/name-health-display/Customize-NPC.jpg)
  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/name-health-display/Humanoid-Properties.png)
</GridContainer>

## Override display names

By default, a humanoid's display name matches the user's Roblox account **Display Name** which is unique and separate from their account **Username**. To show a fully custom name that's unrelated to the user's account, you can override the [Humanoid.DisplayName](../reference/engine/classes/Humanoid.md) property.

### Set directly

You can set the [DisplayName](../reference/engine/classes/Humanoid.md) property of any [Humanoid](../reference/engine/classes/Humanoid.md) instance which you gain reference to through a [Script](../reference/engine/classes/Script.md), such as the [team&nbsp;customization](#user-avatars) example, or directly on an [NPC](#npc-characters) character's **Humanoid** object.

### Set through user input

In some genres like roleplaying or fighting, you may want to provide a method for users to input their own character name, pet character name, etc. that's specific to the experience and isn't tied to their account display name. You can gather this input on the client side through a [TextBox](../reference/engine/classes/TextBox.md) name entry.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/TextBox-Example.jpg)

Once the input is submitted, you can pass it to the server through a [remote event](../scripting/events/remote.md) and then, on the server side, listen for the remote event and assign the [filtered](../ui/text-filtering.md) name to the user character's [Humanoid](../reference/engine/classes/Humanoid.md).

```lua title="LocalScript - Fire Remote Event" highlight="3,4"
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local changeNameEvent = ReplicatedStorage:WaitForChild("ChangeNameEvent")
changeNameEvent:FireServer("Amory")
```

```lua title="Script - Assign Filtered Name" highlight="15,20,23,28"
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local TextService = game:GetService("TextService")

-- Create remote event to receive text from client for filtering
local changeNameEvent = Instance.new("RemoteEvent")
changeNameEvent.Name = "ChangeNameEvent"
changeNameEvent.Parent = ReplicatedStorage

local function onRequestNameChange(player, newName)
	local character = player.Character
	local humanoid = character:FindFirstChildWhichIsA("Humanoid")

	local filterResult
	local success, errorMessage = pcall(function()
		filterResult = TextService:FilterStringAsync(newName, player.UserId)
	end)
	if success then
		local filteredName
		local success, errorMessage = pcall(function()
			filteredName = filterResult:GetNonChatStringForBroadcastAsync()
		end)
		if success and humanoid then
			humanoid.DisplayName = filteredName
		end
	end
end

changeNameEvent.OnServerEvent:Connect(onRequestNameChange)
```

Related: [Subject index](../../Indexes/characters.md) · [Reference home](../../INDEX.md)
