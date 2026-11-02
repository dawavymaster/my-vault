---
title: Detect hits — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: tutorials/curriculums/gameplay-scripting/detect-hits.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/tutorials/curriculums/gameplay-scripting/detect-hits.md
license: CC-BY-4.0 prose; MIT code samples
---

# Detect hits

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/tutorials/curriculums/gameplay-scripting/detect-hits.md) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

**Detecting hits** is the process of identifying when blasts collide with players, then reducing their health accordingly. At a high-level, you can think of this work as either:

1. A physically simulated check of whether a projectile struck the target.
2. An instantaneous check of whether the blaster was aimed at the target.

The type of hit detection you use depends on the gameplay requirements of your game. For example, a physically simulated check is appropriate for a dodgeball game where balls need to leave the hand at a certain velocity, drop as they move through the air, or change direction from weather conditions. However, an instantaneous check is a better match for a laser tag game where beams must have a near-infinite velocity and ignore environmental factors like gravity and wind speed.

Using the [sample laser tag game](https://www.roblox.com/games/14817965191/Laser-Tag-1A) as a reference, this section of the tutorial teaches you about the scripts behind hit detection in the 3D space, including guidance on:

- Getting the blast direction from the current camera values and the player's blaster type.
- Casting rays in a straight path from the blaster as it blasts.
- Validating the blast to prevent exploitation of blaster data.
- Reducing player health according to the blast damage from each type of blaster and how many rays hit the player.

After you complete this section, you can explore additional development topics to enhance your gameplay, such as audio, lighting, and special effects.

## Get blast direction

After a player blasts their blaster, **ReplicatedStorage** ⟩ **Blaster** ⟩ **attemptBlastClient** ⟩ **blastClient** ⟩ **generateBlastData** calls two functions to start the hit detection process: `rayDirections()` and `rayResults()`.

```lua title="generateBlastData"
local rayDirections = getDirectionsForBlast(currentCamera.CFrame, blasterConfig)
local rayResults = castLaserRay(localPlayer, currentCamera.CFrame.Position, rayDirections)
```

The inputs for `rayDirections` are straightforward: the current camera position and rotation values, and the player's blaster type. If the sample laser tag game only gave players blasters that produce a single laser beam, **ReplicatedStorage** ⟩ **LaserRay** ⟩ **getDirectionsForBlast** would be unnecessary because you could use `currentCamera.CFrame.LookVector` to calculate the direction for the blast.

However, because the sample provides an additional blaster type that produces several laser beams with a wide, horizontal spread, `getDirectionsForBlast` must calculate the direction for each laser beam of the spread according to their angles within the blaster configuration:

```lua title="getDirectionsForBlast"
if numLasers == 1 then
	-- For single lasers, they aim straight
	table.insert(directions, originCFrame.LookVector)
elseif numLasers > 1 then
	-- For multiple lasers, spread them out evenly horizontally
	-- over an interval laserSpreadDegrees around the center
	local leftAngleBound = laserSpreadDegrees / 2
	local rightAngleBound = -leftAngleBound
	local degreeInterval = laserSpreadDegrees / (numLasers - 1)

	for angle = rightAngleBound, leftAngleBound, degreeInterval do
		local direction = (originCFrame * CFrame.Angles(0, math.rad(angle), 0)).LookVector
		table.insert(directions, direction)
	end
end
```

To demonstrate this concept further, if you were to include a third blaster type with a wide, **vertical** spread, you could create a new blaster attribute, such as `spreadDirection`, then adjust the [CFrame](../../../reference/engine/datatypes/CFrame.md) calculation to use a different axis. For example, note the difference in the `direction` calculations in the following script below for this hypothetical third blaster type.

```lua
if numLasers == 1 then
	table.insert(directions, originCFrame.LookVector)
elseif numLasers > 1 then
	local leftAngleBound = laserSpreadDegrees / 2
	local rightAngleBound = -leftAngleBound
	local degreeInterval = laserSpreadDegrees / (numLasers - 1)
	for angle = rightAngleBound, leftAngleBound, degreeInterval do
		local direction
		if spreadDirection == "vertical" then
			direction = (originCFrame * CFrame.Angles(math.rad(angle), 0, 0)).LookVector
		else
			direction = (originCFrame * CFrame.Angles(0, math.rad(angle), 0)).LookVector
		end
		table.insert(directions, direction)
	end
end
return directions
```

Ultimately, the `rayDirections()` function returns a table of [Vectors](../../../reference/engine/datatypes/Vector3.md) that represent the direction of each laser beam. If it's helpful, you can add some logging to get a sense of what this data looks like.

```lua title="generateBlastData"
local rayDirections = getDirectionsForBlast(currentCamera.CFrame, blasterConfig)
for _, direction in rayDirections do  -- new line
    print(direction)                  -- new line
end                                   -- new line
local rayResults = castLaserRay(localPlayer, currentCamera.CFrame.Position, rayDirections)
```

## Cast rays

`castLaserRay()`, the second function in **ReplicatedStorage** ⟩ **Blaster** ⟩ **attemptBlastClient** ⟩ **blastClient** ⟩ **generateBlastData**, performs the more complex operations within the script. It begins by specifying parameters so that it can make [Workspace:Raycast()](../../../reference/engine/classes/Workspace.md) calls for raycasting purposes. Raycasting is the process of sending out an invisible ray from a [Vector3](../../../reference/engine/datatypes/Vector3.md) point in a specific direction with a defined length, then checking its path to see where it intersects with other objects.

This information is particularly useful for first-person shooter games because it allows you to see when and where blasts intersect with players or the environment. For example, the following image demonstrates two rays that are casting parallel to each other. According to their point of origin and direction, Ray A misses the wall and continues until it meets its maximum distance, while Ray B collides with the wall. For more information on this process, see [Raycasting](../../../workspace/raycasting.md).



  [Upstream media: A diagram where Ray A continues through the wall, and Ray B collides with the wall.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/gameplay-scripting/Detecting-Hits/Two-Rays.png)



The `castLaserRay()` parameters specify that `Raycast()` calls must consider every part in the workspace **except** the character who blasted. The script then casts a ray for each direction in the `directions` table. If a ray hits something, it generates a [RaycastResult](../../../reference/engine/datatypes/RaycastResult.md), which has five properties:

- [Distance](../../../reference/engine/datatypes/RaycastResult.md) – The distance between the ray origin and the intersection point.
- [Instance](../../../reference/engine/datatypes/RaycastResult.md) – The [BasePart](../../../reference/engine/classes/BasePart.md) or [Terrain](../../../reference/engine/classes/Terrain.md) cell that the ray intersects.
- [Material](../../../reference/engine/datatypes/RaycastResult.md) – The [Material](../../../reference/engine/enums/Material.md) at the intersection point.
- [Position](../../../reference/engine/datatypes/RaycastResult.md) – The [Vector3](../../../reference/engine/datatypes/Vector3.md) position of the intersection between the ray and the Instance.
- [Normal](../../../reference/engine/datatypes/RaycastResult.md) – The [Vector3](../../../reference/engine/datatypes/Vector3.md) of the normal vector of the face the ray intersects with.



By default, `Raycast()` does **not** respect the [BasePart.CanCollide](../../../reference/engine/classes/BasePart.md) property. If some parts in your game are strictly decorative, consider how you want them to behave and see [RaycastParams.RespectCanCollide](../../../reference/engine/datatypes/RaycastParams.md).



The [Instance](../../../reference/engine/datatypes/RaycastResult.md) value is the most critical of these properties for the sample laser tag game's gameplay because it communicates when rays collide with other players. To retrieve this information, the game uses the **ReplicatedStorage** ⟩ **LaserRay** ⟩ **castLaserRay** ⟩ **getPlayerFromDescendant** helper function. If it returns `nil`, the instance isn't part of a player, meaning the ray hit an inanimate object within the environment.

`castLaserRay()` then uses [Position](../../../reference/engine/datatypes/RaycastResult.md) and [Normal](../../../reference/engine/datatypes/RaycastResult.md) to create a new [CFrame](../../../reference/engine/datatypes/CFrame.md) that it calls the ray's `destination`. Every ray has a destination, and it's either where the ray hit in the 3D space, or the point at the end of its maximum distance. Depending on how well your players aim, many or most `taggedPlayer` values are `nil`.

```lua title="castLaserRay"
if result then
	-- The blast hit something, check if it was a player.
    destination = CFrame.lookAt(result.Position, result.Position + result.Normal)
    taggedPlayer = getPlayerFromDescendant(result.Instance)
else
	-- The blast didn't hit anything, so its destination is
	-- the point at its maximum distance.
	local distantPosition = origin + rayDirection * MAX_DISTANCE
	destination = CFrame.lookAt(distantPosition, distantPosition - rayDirection)
	taggedPlayer = nil
end
```



[Distance](../../../reference/engine/datatypes/RaycastResult.md) isn't particularly interesting in this section's scripts, but you could utilize it in unique ways if you want blasters to inflict more damage at a close range. Similarly, this section's scripts don't consider [Material](../../../reference/engine/datatypes/RaycastResult.md), but you could use material types to distinguish between an armored body and a set of weak points during damage calculations.



## Validate the blast

To prevent cheating, the previous chapter [Implementing Blasters](implement-blasters.md) explains how `blastClient` notifies the server of the blast using a [RemoteEvent](../../../reference/engine/classes/RemoteEvent.md) so that it can verify all data that each client sends, such as whether or not they truly tagged another player with their blaster. This ray validation process occurs in **ServerScriptService** ⟩ **LaserBlastHandler** ⟩ **getValidatedBlastData** ⟩ **getValidatedRayResults**, and each check correlates to a nested module script:

1. First, `getValidatedRayResults` calls `validateRayResult` to check that each entry in the `rayResults` table from the client is a [CFrame](../../../reference/engine/datatypes/CFrame.md) and a `Player` (or nil).

1. Next, it calls `isRayAngleFromOriginValid` to compare the expected angles of the laser spread to the ones from the client. This code in particular shows the advantage of using `ReplicatedStorage` because the server can call `getDirectionsForBlast` itself, store the return as the "expected" data, and then compare it against the data from the client.

   Just like blaster validation from the previous chapter, `isRayAngleFromOriginValid` relies on a tolerance value to determine what constitutes an "excessive" difference in angles:

   ```lua title="isRayAngleFromOriginValid"
   local claimedDirection = (rayResult.destination.Position - originCFrame.Position).Unit
   local directionErrorDegrees = getAngleBetweenDirections(claimedDirection, expectedDirection)

   return directionErrorDegrees <= ToleranceValues.BLAST_ANGLE_SANITY_CHECK_TOLERANCE_DEGREES
   ```

   Roblox abstracts away the most involved bits of math, so the result is a short, highly reusable helper function with applicability across a range of games:

   ```lua title="getAngleBetweenDirections"
   local function getAngleBetweenDirections(directionA: Vector3, directionB: Vector3)
       local dotProduct = directionA:Dot(directionB)
       local cosAngle = math.clamp(dotProduct, -1, 1)
       local angle = math.acos(cosAngle)
       return math.deg(angle)
   end
   ```

1. The next check is the most intuitive. Whereas `getValidatedBlastData` uses `DISTANCE_SANITY_CHECK_TOLERANCE_STUDS` to verify that the player who blasted was near the beam's point of origin, `isPlayerNearPosition` uses identical logic to check if the tagged player was near the beam's destination:

   ```lua title="isPlayerNearPosition"
   local distanceFromCharacterToPosition = position - character:GetPivot().Position
   if distanceFromCharacterToPosition.Magnitude > ToleranceValues.DISTANCE_SANITY_CHECK_TOLERANCE_STUDS then
       return false
   end
   ```

1. The final check `isRayPathObstructed` uses a variation of the ray cast operation to check if the ray's destination is behind a wall or other obstruction from the client's position. For example, if a malicious player were to systematically remove all walls from the game to tag other players, the server would check and confirm that the rays are invalid because it knows every object position within the environment.

   ```lua title="isRayPathObstructed"
   local scaledDirection = (rayResult.destination.Position - blastData.originCFrame.Position)
   scaledDirection *= (scaledDirection.Magnitude - 1) / scaledDirection.Magnitude
   ```

No anti-exploit strategy is comprehensive, but it's important to consider how malicious players may approach your game so that you can put checks in place that the server can run to flag suspicious behavior.

## Reduce player health

After verifying that a player tagged another player, the final steps in completing the main gameplay loop in the sample laser tag game are to reduce the tagged player's health, increment the leaderboard, and respawn the player back into the round.

Starting with reducing the tagged player's health, [Spawning and respawning](spawn-respawn.md) covers the distinction between [Player](../../../reference/engine/classes/Player.md) and [Player.Character](../../../reference/engine/classes/Player.md), specifically that a character is a [Humanoid](../../../reference/engine/classes/Humanoid.md) model. [Humanoid](../../../reference/engine/classes/Humanoid.md) models have a [Health](../../../reference/engine/classes/Humanoid.md) property with a default value of 100. Rather than implementing its own system, the sample laser tag game uses this built-in property to keep track of how much damage a player needs before they are tagged out of the round.

The game stores damage values in the `damagePerHit` attribute of each blaster. For example, the blaster that blasts a single laser beam inflicts 10 points of damage, so it takes ten blasts with this blaster to tag out another player. To start the process of tagging a player out, `LaserBlastHandler` calls **ServerScriptService** ⟩ **LaserBlastHandler** ⟩ **processTaggedPlayers**, which checks the now-validated `rayResults` table for players and passes `damagePerHit` to `onPlayerTagged`.



Note that this process occurs for each **ray**, not each player. A blast can have multiple laser beams, so a player can receive damage several times from a single blast.





  [Upstream media: ](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/gameplay-scripting/Detecting-Hits/Reduce-Player-Health.png)



[Health](../../../reference/engine/classes/Humanoid.md) doesn't accept negative values, so `onPlayerTagged` has some logic to keep player health at or above zero. After verifying that player health is above zero, it compares health to `damagePerHit` and uses the smaller of the two values. For example, if a player has 10 health and is hit by a 15 damage laser beam, the laser only inflicts 10 points of damage.

This way of approaching the problem might seem a bit convoluted. For example, why not just set player health to zero if it would be negative? The reason is because setting health values circumvents the force field. Using the [Humanoid:TakeDamage()](../../../reference/engine/classes/Humanoid.md) method ensures that players don't take damage while their force fields are active.

```lua title="onPlayerTagged"
local function onPlayerTagged(playerBlasted: Player, playerTagged: Player, damageAmount: number)
	local character = playerTagged.Character
	local isFriendly = playerBlasted.Team == playerTagged.Team

	-- Disallow friendly fire
	if isFriendly then
		return
	end

	local humanoid = character and character:FindFirstChild("Humanoid")
	if humanoid and humanoid.Health > 0 then
		-- Avoid negative health
		local damage = math.min(damageAmount, humanoid.Health)

		-- TakeDamage ensures health is not lowered if ForceField is active
		humanoid:TakeDamage(damage)
		if humanoid.Health <= 0 then
			-- Award playerBlasted a point for tagging playerTagged
			Scoring.incrementScore(playerBlasted, 1)
		end
	end
end
```

The next step is to increment the leaderboard. It might have seemed unnecessary for `LaserBlastHandler` to include the player who blasted alongside the blast data, but without that information, the game can't credit the player with tagging someone out. Finally, the tagged out player respawns back into the round, which you can review in [Spawning and Respawning](spawn-respawn.md).

The five chapters in this curriculum cover the game's core gameplay loop, but there are still plenty of areas to explore, such as:

- **Blaster visuals**: See **ReplicatedStorage** ⟩ **FirstPersonBlasterVisuals** and **ServerScriptService** ⟩ **ThirdPersonBlasterVisuals**.
- **Audio**: See **ReplicatedStorage** ⟩ **SoundHandler**.
- **Custom Modes**: How could you modify this game to introduce new types of objectives, such as scoring the most points before the time runs out?

For extended gameplay logic for the laser tag game, as well as reusable, high-quality environmental assets, review the [Laser Tag](../../../resources/templates.md#laser-tag) template.



We're interested in hearing from you about your experience following the Gameplay Scripting Curriculum. If you have any questions, concerns, or additional feedback on the process, please comment on our [Gameplay Scripting Curriculum Q&A](https://devforum.roblox.com/t/gameplay-scripting-curriculum-qa/2731896).

Related: [Subject index](../../../../Indexes/tutorials.md) · [Reference home](../../../../INDEX.md)
