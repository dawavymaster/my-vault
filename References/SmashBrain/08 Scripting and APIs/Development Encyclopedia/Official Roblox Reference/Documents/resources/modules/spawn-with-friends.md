---
title: Spawn With Friends — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: resources/modules/spawn-with-friends.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/resources/modules/spawn-with-friends.md
license: CC-BY-4.0 prose; MIT code samples
---

# Spawn With Friends

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/resources/modules/spawn-with-friends.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

It can be challenging to locate friends in-game. The **SpawnWithFriends** [developer module](index.md) automatically moves spawning players near one of their friends present in the game. This module can also be configured to teleport a player on command instead of automatically.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/developer-modules/spawn-with-friends/Showcase.mp4)




	Before spawning occurs, in order to avoid spawning a character inside the map's geometry, the system confirms that there is enough space. Thus, this module might work better in games with large, open spaces.



## Module Usage

### Installation

To use the **SpawnWithFriends** module in a game:

1. From Studio's **Window** menu or **Home** tab toolbar, open the [Toolbox](../../projects/assets/toolbox.md) and select the **Creator Store** tab.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/toolbox/Creator-Store-Tab.png)

1. Make sure the **Models** sorting is selected, then click the **See&nbsp;All** button for **Categories**.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/toolbox/Creator-Store-Categories-See-All.png)

1. Locate and click the **Packages** tile.

1. Locate the **Spawn With Friends** module and click it, or drag-and-drop it into the 3D view.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/developer-modules/spawn-with-friends/Toolbox-Icon.png)

1. In the [Explorer](../../studio/explorer.md) window, move the entire **SpawnWithFriends** model into [ReplicatedStorage](../../reference/engine/classes/ReplicatedStorage.md). Upon running the game the module will begin running.

### Restricted Spawn Areas

This module may result in players spawning in restricted areas like VIP rooms, access-only spaces, etc. To prevent players from teleporting to these areas:

1. Fill the restricted area with invisible [Anchored](../../reference/engine/classes/BasePart.md) blocks. Make sure [CanCollide](../../reference/engine/classes/BasePart.md), [CanTouch](../../reference/engine/classes/BasePart.md), and [CanQuery](../../reference/engine/classes/BasePart.md) are **disabled** for all blocks.

   

     [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/developer-modules/spawn-with-friends/Restricted-Block.jpg)
     
Block filling the entire prison room to prevent players from spawning inside

   


1. Using the [Tags](../../studio/properties.md#instance-tags) section of each block's properties, apply the tag `RestrictedSpawnArea` so that [CollectionService](../../reference/engine/classes/CollectionService.md) detects them.

1. Paste the following code into a [Script](../../reference/engine/classes/Script.md) within **ServerScriptService**.

   ```lua title="Script"
   local ReplicatedStorage = game:GetService("ReplicatedStorage")
   local CollectionService = game:GetService("CollectionService")

   local SpawnWithFriends = require(ReplicatedStorage.SpawnWithFriends)

   local function validator(playerToTeleport, destinationPlayer, teleportationPoint)
   	-- Iterate through all tagged parts
   	for _, area in CollectionService:GetTagged("RestrictedSpawnArea") do
   		local relativePosition = area.CFrame:PointToObjectSpace(teleportationPoint.Position)
   		local size = area.Size
   		local inXBounds = relativePosition.X < size.X / 2 and relativePosition.X > -size.X / 2
   		local inZBounds = relativePosition.Z < size.Z / 2 and relativePosition.Z > -size.Z / 2
   		if inXBounds and inZBounds then
   			return false  -- Spawn destination is within restricted area; abort teleportation
   		end
   	end
   	return true  -- Spawn destination doesn't overlap any restricted area; proceed with teleportation
   end

   SpawnWithFriends.setTeleportationValidator(validator)
   ```

## API Reference

### Functions

#### configure



configure(config: [table](https://create.roblox.com/docs/reference/engine/libraries/table.md%29)



Overrides default configuration options through the following keys/values in the `config` table. This function can only be called from a [Script](../../reference/engine/classes/Script.md).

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
		<td>`teleportToFriendOnRespawn`</td>
		<td>If set to `false`, teleportation to a friend will only happen manually via [teleportToRandomFriend](#teleporttorandomfriend).</td>
		<td>true</td>
	</tr>
	<tr>
		<td>`teleportDistance`</td>
		<td>How far away players should spawn from each other, measured in studs.</td>
		<td>5</td>
	</tr>
	<tr>
		<td>`maxCharacterVelocity`</td>
		<td>Characters moving faster than this value won't be picked as teleportation candidates, for instance those in moving vehicles.</td>
		<td>48</td>
	</tr>
	<tr>
		<td>`bypassFriendshipCheck`</td>
		<td>If set to true, **all** players will be candidates for teleportation, not just friends.</td>
		<td>false</td>
	</tr>
	<tr>
		<td>`showLogs`</td>
		<td>Whether or not to display log messages in the output.</td>
		<td>false</td>
	</tr>
</tbody>
</table>

```lua title="Script" highlight="5-11"
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local SpawnWithFriends = require(ReplicatedStorage.SpawnWithFriends)

SpawnWithFriends.configure({
	teleportToFriendOnRespawn = true,
	teleportDistance = 5,
	maxCharacterVelocity = 48,
	bypassFriendshipCheck = false,
	showLogs = false
})
```

#### teleportToRandomFriend



teleportToRandomFriend(playerToTeleport: [Player](https://create.roblox.com/docs/reference/engine/classes/Player.md%29): `boolean`



Manually triggers teleportation of a player to one of their friends in the game. Returns a boolean indicating whether or not teleportation succeeded; failure to teleport can be caused by the absence of friends in the server or the inability to find an unobstructed teleportation point. This function can only be called from a [Script](../../reference/engine/classes/Script.md).

#### setTeleportationValidator



setTeleportationValidator(validator: `function`)



Allows you to perform custom pre-teleportation checks by hooking up a validator callback function. The callback receives three parameters:

<table>
<thead>
	<tr>
		<th>Parameter</th>
		<th>Description</th>
	</tr>
</thead>
<tbody>
	<tr>
		<td>`playerToTeleport`</td>
		<td>Reference to the [Player](../../reference/engine/classes/Player.md) that is being teleported.</td>
	</tr>
	<tr>
		<td>`destinationPlayer`</td>
		<td>Reference to the target [Player](../../reference/engine/classes/Player.md) that `playerToTeleport` is being teleported to.</td>
	</tr>
	<tr>
		<td>`teleportationPoint`</td>
		<td>[CFrame](../../reference/engine/datatypes/CFrame.md) where `playerToTeleport` is teleporting to.</td>
	</tr>
</tbody>
</table>

This function and its callback can only be used in a [Script](../../reference/engine/classes/Script.md) and the callback returns a boolean indicating whether teleportation should proceed. For example, the `return` logic in the following validator function ensures that the spawning player and destination player are on the same team.

```lua title="Script" highlight="6-8, 10"
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local SpawnWithFriends = require(ReplicatedStorage.SpawnWithFriends)

-- Teleports players only if they are on the same team
local function validator(playerToTeleport, destinationPlayer, teleportationPoint)
	return playerToTeleport.Team == destinationPlayer.Team
end

SpawnWithFriends.setTeleportationValidator(validator)
```

Related: [Subject index](../../../Indexes/resources.md) · [Reference home](../../../INDEX.md)
