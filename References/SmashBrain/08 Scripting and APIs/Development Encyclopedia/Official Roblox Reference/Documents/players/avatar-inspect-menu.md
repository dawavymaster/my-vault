---
title: Avatar Inspect Menu — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: players/avatar-inspect-menu.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/players/avatar-inspect-menu.md
license: CC-BY-4.0 prose; MIT code samples
---

# Avatar Inspect Menu

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/players/avatar-inspect-menu.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

The **Avatar Inspect Menu** allows users to view another user's Roblox avatar character, try on items, and even make purchases within a game. Roblox enables this menu by default and users in your game can access this menu in three ways:

- Opening the game's main menu and clicking the **View** button next to a user in the **Players** tab.
- Clicking on a user's name in the player list.
- Selecting the Inspect option in the [Avatar Context Menu](avatar-context-menu.md), an opt-in feature which provides additional user-to-user social interaction.

You can customize a user's **Avatar Inspect Menu** in the following ways:

- Change the inspect target from the user's Roblox avatar to their [current in-game appearance](#inspect-currently-equipped-items).
- Change the inspect target to a [specific User ID](#inspect-specific-users), even if they are not in the game.

For more specific catalog access, you can also use the [Avatar Editor Service](avatar-editor.md) to access and make changes to a user's platform-wide avatar within a game.

## Inspect currently equipped items

By default, the Inspect Menu shows the same information as the user's Roblox Avatar profile page. The avatar outfit may not match the user's current appearance, since you may have opted to equip different accessories or avatar items at that specific moment.

In the cases where the default Inspect Menu may not be accurate to the current character's outfit, you can inspect a character's current outfit with the following steps:

1. Disable the default profile-based Inspect Menu by setting [GuiService:SetInspectMenuEnabled()](../reference/engine/classes/GuiService.md) with a value of **false**.
2. Get a current [HumanoidDescription](../reference/engine/classes/HumanoidDescription.md) from the target player character.
3. Call [GuiService:InspectPlayerFromHumanoidDescription()](../reference/engine/classes/GuiService.md) to load the Inspect menu based off of the [HumanoidDescription](../reference/engine/classes/HumanoidDescription.md).

Use the following code sample to inspect the currently equipped items of a specific player:

```lua
local GuiService = game:GetService("GuiService")
local Players = game:GetService("Players")
local player = Players.LocalPlayer

-- Make profile-based Inspect Menu inaccessible
GuiService:SetInspectMenuEnabled(false)

local humanoid = player.Character and player.Character:FindFirstChildWhichIsA("Humanoid")
if humanoid then
	-- Get current HumanoidDescription from a player character
	local humanoidDescription = humanoid:GetAppliedDescription()

	-- Load the inspect menu from a humanoid description
	GuiService:InspectPlayerFromHumanoidDescription(humanoidDescription, player.Name)
end
```

## Inspect specific users

The Avatar Inspect Menu can inspect players who aren't in the current game. You can use [GuiService:InspectPlayerFromUserId()](../reference/engine/classes/GuiService.md) to inspect a player from any [Player.UserId](../reference/engine/classes/Player.md).

Use the following code sample to open the Avatar Inspect Menu based on a [UserId](../reference/engine/classes/Player.md):

```lua
local GuiService = game:GetService("GuiService")
local Players = game:GetService("Players")

-- Get user ID by username
local success, userId = pcall(function()
	return Players:GetUserIdFromNameAsync("RobloxUser")
end)

if success then
	GuiService:InspectPlayerFromUserId(userId)
end
```

Related: [Subject index](../../Indexes/players.md) · [Reference home](../../INDEX.md)
