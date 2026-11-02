---
title: Users and players — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: players/index.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/players/index.md
license: CC-BY-4.0 prose; MIT code samples
---

# Users and players

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/players/index.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

When a Roblox user joins a game, they are represented as a [Player](../reference/engine/classes/Player.md) in the [DataModel](../reference/engine/classes/DataModel.md). This [Player](../reference/engine/classes/Player.md) object contains information about the user that's universal across games, such as their username, friend list, and saved [avatar character](../characters/index.md#player-characters), as well as properties, methods, and events that affect the user's [lifecycle](#lifecycle) between joining and leaving the game. Each [Player](../reference/engine/classes/Player.md) object also parents four important [containers](#containers) that you can use to customize a user's experience: [Backpack](../reference/engine/classes/Backpack.md), [StarterGear](../reference/engine/classes/StarterGear.md), [PlayerGui](../reference/engine/classes/PlayerGui.md), and [PlayerScripts](../reference/engine/classes/PlayerScripts.md).

Each [Player](../reference/engine/classes/Player.md) also exposes a [Player.User](../reference/engine/classes/Player.md) property, which is a [User](../reference/engine/datatypes/User.md) value representing the player's domain-scoped identity within the current game. For more information on how user identification works, including domain-scoped user IDs and the [User](../reference/engine/datatypes/User.md) type, see [Users and domain-scoped user IDs](users.md).

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/explorer/Players-Player-Hierarchy.png)

## Lifecycle

The [Players](../reference/engine/classes/Players.md) service contains all the [Player](../reference/engine/classes/Player.md) instances in a game. Client and server-side scripts can both connect to the [Players.PlayerAdded](../reference/engine/classes/Players.md) and [Players.PlayerRemoved](../reference/engine/classes/Players.md) events to perform actions in response to the lifecycle of a [Player](../reference/engine/classes/Player.md) object. Scripts can also connect to the [Player.CharacterAdded](../reference/engine/classes/Player.md) and [Player.CharacterRemoving](../reference/engine/classes/Player.md) events to perform gameplay-related actions for when the character spawns or despawns.

### User join

When a user client connects to a game, the [Players.PlayerAdded](../reference/engine/classes/Players.md) event fires and passes the [Player](../reference/engine/classes/Player.md) object of the user who joins; you can use this object for numerous purposes such as loading [user data](../cloud-services/data-stores-vs-memory-stores.md) from a data store or assigning the player to a [team](teams.md).

For example, to load a user's data when they join a game, use the [PlayerAdded](../reference/engine/classes/Players.md) event in a [Script](../reference/engine/classes/Script.md) to retrieve the user's data stored in a data store under their user ID:

```lua title="Script in ServerScriptService"
local DataStoreService = game:GetService("DataStoreService")
local Players = game:GetService("Players")

local playerDataStore = DataStoreService:GetDataStore("PlayerData")

Players.PlayerAdded:Connect(function(player)
	local userId = player.UserId

	-- Read data store key
	local getSuccess, currentData = pcall(function()
		return playerDataStore:GetAsync(userId)
	end)

	if getSuccess then
		print(currentData)
	end

	-- Do further actions with currentData
end)
```

### Character spawn

By default, a user's [Player.Character](../reference/engine/classes/Player.md) model represents their platform avatar and [Players.CharacterAutoLoads](../reference/engine/classes/Players.md) is `true`, meaning the character model automatically spawns when the user joins a game.

When a user's [Player.Character](../reference/engine/classes/Player.md) spawns, [Scripts](../reference/engine/classes/Script.md) and [LocalScripts](../reference/engine/classes/LocalScript.md) in [StarterCharacterScripts](../reference/engine/classes/StarterCharacterScripts.md) clone into the character model and the [Player.CharacterAdded](../reference/engine/classes/Player.md) event fires.
This event passes the new character model to its listeners which you can use to find the character's [Humanoid](../reference/engine/classes/Humanoid.md) object and modify its behavior. For example, you can use [Humanoid:ApplyDescription()](../reference/engine/classes/Humanoid.md) to change the outfit of the avatar.

### Character despawn

When the player's [Humanoid](../reference/engine/classes/Humanoid.md) dies, the server automatically removes the character model after the amount of time specified by [Players.RespawnTime](../reference/engine/classes/Players.md). You can then use the [Player.CharacterRemoving](../reference/engine/classes/Player.md) event to reset other objects or update data associated with the character.

### User leave

When a user client disconnects from a game, the server destroys its associated [Player](../reference/engine/classes/Player.md) object inside the [Players](../reference/engine/classes/Players.md) service. At this point, the [Players.PlayerRemoving](../reference/engine/classes/Players.md) event fires and passes the [Player](../reference/engine/classes/Player.md) object of the user who disconnected. You can use this for numerous purposes such as saving user data, removing player stats from a scoreboard, or destroying player‑created models in the game.

The following example [Script](../reference/engine/classes/Script.md) listens to the [PlayerRemoving](../reference/engine/classes/Players.md) event and attempts to save the user's data in a data store under their user ID:

```lua title="Script in ServerScriptService"
local DataStoreService = game:GetService("DataStoreService")
local Players = game:GetService("Players")

local playerDataStore = DataStoreService:GetDataStore("PlayerData")

Players.PlayerRemoving:Connect(function(player)
	local userId = player.UserId

	-- Get the player's data state in the game
	local currentData = getCurrentData(player)

	-- Save to data store
	local setSuccess, errorMessage = pcall(function()
	    playerDataStore:SetAsync(userId, currentData)
	end)

	if not setSuccess then
	    warn(errorMessage)
	end
end)
```

## Containers

Each [Player](../reference/engine/classes/Player.md) object representing a user's client stores several important containers: [Backpack](../reference/engine/classes/Backpack.md), [StarterGear](../reference/engine/classes/StarterGear.md), [PlayerGui](../reference/engine/classes/PlayerGui.md), and [PlayerScripts](../reference/engine/classes/PlayerScripts.md). At game runtime, several containers in the "edit" data model copy their contents over to these [Player](../reference/engine/classes/Player.md) containers, including [StarterGui](../reference/engine/classes/StarterGui.md) to [PlayerGui](../reference/engine/classes/PlayerGui.md), [StarterPack](../reference/engine/classes/StarterPack.md) to [Backpack](../reference/engine/classes/Backpack.md), and [StarterPlayerScripts](../reference/engine/classes/StarterPlayerScripts.md) to [PlayerScripts](../reference/engine/classes/PlayerScripts.md).



	[Upstream media: A diagram that maps objects between ](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/scripting/client-server/Data-Model-Mapping.png)







### Backpack


[Tool](../reference/engine/classes/Tool.md) objects in the [Backpack](../reference/engine/classes/Backpack.md) make up the player's inventory and display as icon buttons at the bottom of the screen. See [in‑game tools](tools.md) for more information.

As illustrated above, the contents of [StarterPack](../reference/engine/classes/StarterPack.md) and the player's [StarterGear](../reference/engine/classes/StarterGear.md) clone to [Backpack](../reference/engine/classes/Backpack.md) when a player's [Character](../reference/engine/classes/Player.md) spawns. When the character dies, the client destroys the [Backpack](../reference/engine/classes/Backpack.md) and replaces it with a new one.

To disable the default Roblox inventory GUI and replace it with your own, call [StarterGui:SetCoreGuiEnabled()](../reference/engine/classes/StarterGui.md) in a [LocalScript](../reference/engine/classes/LocalScript.md) as outlined in [disable&nbsp;default&nbsp;UI](disable-ui.md).




### StarterGear


When a player's character spawns, the contents of that player's [StarterGear](../reference/engine/classes/StarterGear.md) are copied into the [Backpack](../reference/engine/classes/Backpack.md). Additionally, when a player connects to a game that permits gear, all of the appropriate gear [Tools](../reference/engine/classes/Tool.md) that the player owns are inserted into that player's [StarterGear](../reference/engine/classes/StarterGear.md).

Unlike [StarterPack](../reference/engine/classes/StarterPack.md), [StarterGear](../reference/engine/classes/StarterGear.md) isn't a service but rather a child of each [Player](../reference/engine/classes/Player.md) object, so its contents are player‑specific. To use [StarterGear](../reference/engine/classes/StarterGear.md), navigate to your start place's **Permissions** page and then enable gear by its genre or choose specific types to allow.



Always test games after adding gear to them to check that users can't easily abuse them there. Gear may include [Script](../reference/engine/classes/Script.md) objects which allow the player to perform actions that you might not consider; for example, navigational gear might allow the player to access a part of the map that you don't want them to, and weapon gear may allow the holder to damage other players, possibly without retribution or retaliation.






### PlayerGui


The [PlayerGui](../reference/engine/classes/PlayerGui.md) container stores objects that create the player's GUI. If a [ScreenGui](../reference/engine/classes/ScreenGui.md) is a descendant of [PlayerGui](../reference/engine/classes/PlayerGui.md), any [GuiObject](../reference/engine/classes/GuiObject.md) inside that [ScreenGui](../reference/engine/classes/ScreenGui.md) displays on the player's screen.

As illustrated above, the contents of [StarterGui](../reference/engine/classes/StarterGui.md) automatically copy into the player's [PlayerGui](../reference/engine/classes/PlayerGui.md) when their player [Character](../reference/engine/classes/Player.md) spawns. If [StarterGui.ResetPlayerGuiOnSpawn](../reference/engine/classes/StarterGui.md) is set to `true`, all the contents of a player's [PlayerGui](../reference/engine/classes/PlayerGui.md) are cleared and replaced with the contents of [StarterGui](../reference/engine/classes/StarterGui.md) every time the player's character respawns.

Note that if [Players.CharacterAutoLoads](../reference/engine/classes/Players.md) is set to `false`, the character
won't spawn and [StarterGui](../reference/engine/classes/StarterGui.md) contents won't copy over until
[Player:LoadCharacterAsync()](../reference/engine/classes/Player.md) is called.




### PlayerScripts


The [PlayerScripts](../reference/engine/classes/PlayerScripts.md) container is created automatically when a player
joins the game and its main purpose is to contain client scripts copied from the
[StarterPlayerScripts](../reference/engine/classes/StarterPlayerScripts.md) container within the [StarterPlayer](../reference/engine/classes/StarterPlayer.md) service. It is especially useful for scripts that aren't tied to a user's character life cycle, such as the general chat system or player input controls.

Unlike the [Backpack](../reference/engine/classes/Backpack.md) and [PlayerGui](../reference/engine/classes/PlayerGui.md) containers, the
[PlayerScripts](../reference/engine/classes/PlayerScripts.md) container is not accessible to the server and server‑side
[Script](../reference/engine/classes/Script.md) objects will not run when parented to [PlayerScripts](../reference/engine/classes/PlayerScripts.md).





## Ban users

To ensure civility and fair play in your games, you can ban users who violate rules or community guidelines. You can modify ban durations, ban messages, and even extend bans to potential alternate accounts. When using this feature, you must follow banning [guidelines](#ban-guidelines) and [messaging](#message-guidelines).

You have several options for working with bans:

- Each game page on the [Creator Hub](https://create.roblox.com/) has a [Bans](../production/bans.md) dashboard.
- For programmatic usage with the engine API, see [Players:BanAsync()](../reference/engine/classes/Players.md).
- For Open Cloud, see [bans and blocks](https://create.roblox.com/docs/cloud/features/bans-and-blocks).

### Device blocking

In addition to banning an account, [Players:BanAsync()](../reference/engine/classes/Players.md) supports **device blocking** through the `ApplyDeviceBlock` field in its config table. When you ban a user who is currently connected to your game with `ApplyDeviceBlock` set to `true`, the device associated with that user is also blocked from rejoining for 24 hours. This option adds friction against ban evasion; banned players can't immediately rejoin the game from a new account on the same device.

- Device blocking currently only applies to players on desktop (Windows and macOS). It does not apply to mobile devices or consoles.
- The device block does not propagate as a ban to any other accounts that have used the device.
- Calling the unban API on the affected user immediately removes any active device block associated with that user's device, allowing them to rejoin the game.

### Ban guidelines

When implementing bans in your game, adhere to the following guidelines:

- Game rules must not contradict Roblox's [Community Standards](https://en.help.roblox.com/hc/en-us/articles/203313410-Roblox-Community-Standards) and [Terms of Use](https://en.help.roblox.com/hc/en-us/articles/115004647846-Roblox-Terms-of-Use). For example, you cannot create a game rule that excludes someone because of their gender, as this violates [Roblox's Discrimination, Slurs, and Hate Speech policy](https://en.help.roblox.com/hc/en-us/articles/203313410-Roblox-Community-Standards#discrimination-slurs-and-hate-speech).
- Creators must clearly state their game rules somewhere accessible to all users.
- Creators must apply their game rules fairly and not arbitrarily target certain users.
- Users can appeal to creators directly if they believe their ban was incorrect. Roblox will not mediate these appeals, unless the user believes the creator's game rules or enforcement of their rules violate the [Community Standards](https://en.help.roblox.com/hc/en-us/articles/203313410-Roblox-Community-Standards).
- Roblox can moderate a game if there is reason to believe that a creator's game rules or enforcement of their rules violate the [Community Standards](https://en.help.roblox.com/hc/en-us/articles/203313410-Roblox-Community-Standards).

### Message guidelines

When a user is banned, they receive an error modal displaying information such as the ban length and reason. In the text-filtered message, you can include additional information such as appeal or contact information as long as you meet Roblox's [Community Standards](https://en.help.roblox.com/hc/en-us/articles/203313410-Roblox-Community-Standards).

For example, in your ban messages, you are allowed to reference brand names and platforms:

- "Visit the Discord in my group/game page"
- "Message me on Twitter or X"

Mentions of personal information or direct links are not allowed in this message field. This includes posting a specific username or handle, or providing a direct link to a Discord server or X account.

Related: [Subject index](../../Indexes/players.md) · [Reference home](../../INDEX.md)
