---
title: Teleport between places — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: projects/teleport.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/projects/teleport.md
license: CC-BY-4.0 prose; MIT code samples
---

# Teleport between places

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/projects/teleport.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

Many games are subdivided into multiple [places](../production/publishing/publish-games-and-places.md#create-additional-places), such as a fantasy world with towns, castles, dungeons, and a vast forest. Use [TeleportService](../reference/engine/classes/TeleportService.md) to teleport users between places, to different servers, or even to other games.



[TeleportService](../reference/engine/classes/TeleportService.md) doesn't support playtesting in Roblox Studio. You must publish the game and test in the Roblox client.



## Teleport players

To teleport players, use [TeleportService:TeleportAsync()](../reference/engine/classes/TeleportService.md). This method accepts three parameters:

- The [PlaceId](../reference/engine/classes/DataModel.md) for users to teleport to.
- An array containing the [Player](../reference/engine/classes/Player.md) instances you want to teleport.
- An optional [TeleportOptions](../reference/engine/classes/TeleportOptions.md) instance that contains custom properties for the [TeleportAsync()](../reference/engine/classes/TeleportService.md) call.

```lua
local Players = game:GetService("Players")
local TeleportService = game:GetService("TeleportService")

local TARGET_PLACE_ID = 12345678901234 -- replace with your own
local playerToTeleport = Players:GetPlayers()[1] -- get the first user in the game

TeleportService:TeleportAsync(TARGET_PLACE_ID, {playerToTeleport})
```

To get the appropriate players to teleport, you might use a [BasePart.Touched](../reference/engine/classes/BasePart.md) or a [ProximityPrompt.Triggered](../reference/engine/classes/ProximityPrompt.md) event to get an individual [Player](../reference/engine/classes/Player.md). Then you can check if the player is part of a team ([Player.Team](https://create.roblox.com/docs/reference/engine/classes/Player.md%29) or party ([Player.PartyId](https://create.roblox.com/docs/reference/engine/classes/Player.md%29). Finally, you can use [Team:GetPlayers()](../reference/engine/classes/Team.md) or [SocialService:GetPlayersByPartyId()](../reference/engine/classes/SocialService.md) if you want to teleport the entire group rather than just the individual.



To reduce client-side exploits, you can only call [TeleportAsync()](../reference/engine/classes/TeleportService.md) from server scripts. The client-side [Teleport()](../reference/engine/classes/TeleportService.md) method is deprecated and should not be used for new work, even if your place is configured as "Fully Open." For more information, see [Configure secure teleportation](#configure-secure-teleportation).



## Configure secure teleportation

Three settings handle teleport security.

Setting | Description
:--- | :---
(Creator Dashboard) **Audience** > **Access Settings** > **Access Control for Places** | Controls whether players can join any place in your game or must first join the [start place](../production/publishing/publish-games-and-places.md#create-games).
(Creator Dashboard) **Place** > **Access** > **Direct Access Control** | Overrides your game-level **Access Control for Places** setting for a non-start place.
(Studio) **File** > **Experience Settings** > **Security** > **Allow Third Party Teleports** | Controls teleports from your game to **games that you don't own**. You can leave this setting disabled and still teleport players between published games you own.

**Access Control for Places** controls players teleporting **into** your game and is the most critical setting for preventing teleport-based exploits.

[Access control for places on the Creator Hub](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/players/teleport-access-control.png)

- If you choose **Fully open**, players can join any place in your game through teleports from any game, including deep links, game invites, joining a friend, and more.

  This is a good choice if your game has several places and you want friends to be able to easily join each other no matter which place they're in. If you don't choose this option, players who try to join their friends in non-start places will instead join your game's start place.

- If you choose **Limited to same universe**, players can only join non-start places through teleports within your games. This setting allows both client- and server-initiated teleports.

  This is a good choice if you have a legacy game that you don't want to [migrate to secure teleports](#migrate-to-secure-teleports).

- If you choose **Secure within universe only**, players can only join non-start places through server-initiated teleports within this game.

  This is a good choice if your game has a strict progression system before players can access certain areas. It's also a good choice if your game has a test place that players shouldn't have access to or for places that exclusively use reserved servers.



Ultimately, your **Access Control for Places** setting depends on the type of game you want to build. Many games don't need secure teleports.



### Migrate to secure teleports

If you have an existing game that uses client-side teleports and want to require server-initiated teleports, the goal is to move all teleport logic out of client scripts and into server scripts:

1. Find all client scripts that call [Teleport()](../reference/engine/classes/TeleportService.md).
1. Change these calls to instead fire [remote events](../scripting/events/remote.md). Alternatively, you can change the calls to instead use [ProximityPrompts](../reference/engine/classes/ProximityPrompt.md), [ClickDetectors](../reference/engine/classes/ClickDetector.md), or even just the [BasePart.Touched](../reference/engine/classes/BasePart.md) event.
1. Reimplement the teleport in a server script using [TeleportAsync()](../reference/engine/classes/TeleportService.md).
1. When no more [Teleport()](../reference/engine/classes/TeleportService.md) calls exist, change **Access Control for Places** to **Secure**.

## Create custom teleport screens

When a user triggers a teleport, they see the standard Roblox loading screen as they wait for the new place to load. If desired, you can add a custom teleport screen by calling [TeleportService:SetTeleportGui()](../reference/engine/classes/TeleportService.md) on the client.

The following example sets a customized [ScreenGui](../reference/engine/classes/ScreenGui.md) from [ReplicatedStorage](../reference/engine/classes/ReplicatedStorage.md). Any scripts within the [ScreenGui](../reference/engine/classes/ScreenGui.md) do **not** run.

```lua
local TeleportService = game:GetService("TeleportService")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local teleportGui = ReplicatedStorage.TeleportGui

TeleportService:SetTeleportGui(teleportGui)
```

## Customize teleport options

You can customize teleportations, such as [teleporting users to a specific server](#teleport-to-specific-servers) and [sending user data along with teleports](#send-user-data-along-with-teleports), by setting the [TeleportOptions](../reference/engine/classes/TeleportOptions.md) instance and passing it to the [TeleportService:TeleportAsync()](../reference/engine/classes/TeleportService.md) method.

### Teleport to specific servers

To teleport users to specific servers, set the target server using [TeleportOptions](../reference/engine/classes/TeleportOptions.md) and pass it to the [TeleportAsync()](../reference/engine/classes/TeleportService.md) method. If you don't specify a server, users are teleported into a public server; the information of the first user in the list is used for matchmaking.

To teleport users to a specific public server, set the [TeleportOptions.ServerInstanceId](../reference/engine/classes/TeleportOptions.md) property as a valid instance ID, which is a unique identifier for a public server.

```lua
local teleportOptions = Instance.new("TeleportOptions")
teleportOptions.ServerInstanceId = targetServerId
```

To teleport users to a specific reserved server, set a valid [TeleportOptions.ReservedServerAccessCode](../reference/engine/classes/TeleportOptions.md), which is a unique code for entering a reserved server.

```lua
local teleportOptions = Instance.new("TeleportOptions")
teleportOptions.ReservedServerAccessCode = reservedServerCode
```

To teleport users to a new reserved server, set [TeleportOptions.ShouldReserveServer](../reference/engine/classes/TeleportOptions.md) to true.

```lua
local teleportOptions = Instance.new("TeleportOptions")
teleportOptions.ShouldReserveServer = true
```

### Send user data along with teleports

Teleporting a user between places discards any local data associated with that user. You can use the following approaches to handle data persistence between places:

- If your game utilizes **secure** user data like in-game currency or inventory, implement [data stores](../cloud-services/data-stores/index.md) or [memory stores](../cloud-services/memory-stores/index.md) to maintain data from place to place.

- To send basic **non-secure** data from place to place, call [TeleportOptions:SetTeleportData()](../reference/engine/classes/TeleportOptions.md) before passing it to [TeleportAsync()](../reference/engine/classes/TeleportService.md). **Don't** pass secure data using this method; the data is visible to the client and unencrypted.

```lua
local teleportData = {
    randomNumber = RNG:NextInteger(1, 100),
}

local teleportOptions = Instance.new("TeleportOptions")
teleportOptions:SetTeleportData(teleportData)
```

To retrieve all data when a user arrives at the new place after a teleport, use the [Player:GetJoinData()](../reference/engine/classes/Player.md) function, which returns a dictionary with a `TeleportData` key.

```lua
local Players = game:GetService("Players")

local function onPlayerAdded(player)
    local joinData = player:GetJoinData()
    local teleportData = joinData.TeleportData
    local randomNumber = teleportData.randomNumber

    print(player.Name .. " joined with the number " .. randomNumber)
end

Players.PlayerAdded:Connect(onPlayerAdded)
```

To retrieve only the teleport data on the client, you can use [TeleportService:GetLocalPlayerTeleportData()](../reference/engine/classes/TeleportService.md).

## Handle failed teleports

Like any API call that involves network requests, teleports can fail and throw an error. Wrap them in protected calls (`LuaGlobals.pcall()`). Some failures benefit from retries, particularly those involving reserved servers, so we recommend retrying some number of times on failure.

Even if a call succeeds and the teleport initiates, it can still fail at the last moment without throwing an error and leave the user in the server. When this happens, it triggers the [TeleportService.TeleportInitFailed](../reference/engine/classes/TeleportService.md) event.

The following example [ModuleScript](../reference/engine/classes/ModuleScript.md) returns a single `SafeTeleport` function that teleports players in a protected call with retry logic. It also has a `handleFailedTeleport` function to deal with situations in which the call was successful, but the teleport didn't occur.

```lua
local TeleportService = game:GetService("TeleportService")

local ATTEMPT_LIMIT = 5
local RETRY_DELAY = 1
local FLOOD_DELAY = 15

local function SafeTeleport(placeId, players, options)
    local attemptIndex = 0
    local success, result -- define pcall results outside of loop so results can be reported later on

    repeat
        success, result = pcall(function()
            return TeleportService:TeleportAsync(placeId, players, options) -- teleport the user in a protected call to prevent erroring
        end)
        attemptIndex += 1
        if not success then
            task.wait(RETRY_DELAY)
        end
    until success or attemptIndex == ATTEMPT_LIMIT -- stop trying to teleport if call was successful, or if retry limit has been reached

    if not success then
        warn(result) -- print the failure reason to output
    end

    return success, result
end

local function handleFailedTeleport(player, teleportResult, errorMessage, targetPlaceId, teleportOptions)
    if teleportResult == Enum.TeleportResult.Flooded then
        task.wait(FLOOD_DELAY)
    elseif teleportResult == Enum.TeleportResult.Failure then
        task.wait(RETRY_DELAY)
    else
        -- if the teleport is invalid, report the error instead of retrying
        error(("Invalid teleport [%s]: %s"):format(teleportResult.Name, errorMessage))
    end

    SafeTeleport(targetPlaceId, {player}, teleportOptions)
end

TeleportService.TeleportInitFailed:Connect(handleFailedTeleport)

return SafeTeleport
```

The `SafeTeleport` function receives the same arguments as the [TeleportAsync()](../reference/engine/classes/TeleportService.md) function. You can use the following script with the `SafeTeleport` function to perform teleports from anywhere in your game:

```lua
local Players = game:GetService("Players")
local TeleportService = game:GetService("TeleportService")
local ServerScriptService = game:GetService("ServerScriptService")

local SafeTeleport = require(ServerScriptService.SafeTeleport)

local PLACE_TO_TELEPORT_TO = 12345678

local function teleport(touchPart)
    local playerToTeleport = game.Players:GetPlayerFromCharacter(touchPart.Parent)

    if playerToTeleport then
        SafeTeleport(PLACE_TO_TELEPORT_TO, {playerToTeleport})
    end
end

script.Parent.Touched:Connect(teleport)
```

Related: [Subject index](../../Indexes/projects.md) · [Reference home](../../INDEX.md)
