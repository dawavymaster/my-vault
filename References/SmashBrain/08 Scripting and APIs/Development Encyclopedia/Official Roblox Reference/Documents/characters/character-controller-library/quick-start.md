---
title: CCL quick start — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: characters/character-controller-library/quick-start.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/characters/character-controller-library/quick-start.md
license: CC-BY-4.0 prose; MIT code samples
---

# CCL quick start

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/characters/character-controller-library/quick-start.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

import Enable from '../../includes/studio/character-controller.md'

In the [Character Controller Library](index.md) (CCL), traditional character abilities (run, climb, jump, swim, etc.) are easily configurable through scripting. For custom character mechanics such as dashing, aiming, wall‑jumping, and more, see [custom abilities](custom-abilities.md).

## Enable CCL

<Enable components={props.components} />

## Configuration

Through a script that runs from [ServerScriptService](../../reference/engine/classes/ServerScriptService.md), you can experiment with the built‑in ability [attributes](#attributes). You can also modify specific [controllers](#controllers) to adjust the physical simulation of the character and its interaction with the environment, such as the character's base movement speed.

### Attributes

At runtime, CCL exposes each built-in ability as a [Configuration](../../reference/engine/classes/Configuration.md) in the character's `Abilities` folder. This folder usually lives under `AbilityManagerActor`, but it can live directly under the character in setups without an actor. Use `AvatarAbilities.getAbilityConfigurationForCharacter()` to access an ability configuration from either setup.

Each ability contains easy-to-configure [attributes](../../studio/properties.md#instance-attributes) such as those noted in the table below. Some attributes correspond to legacy [Humanoid](../../reference/engine/classes/Humanoid.md) properties. This relationship identifies equivalent settings, not bidirectional synchronization. The compatibility layer copies changes from these [Humanoid](../../reference/engine/classes/Humanoid.md) properties to the corresponding ability attributes. Jumping attributes initially use the corresponding [StarterPlayer](../../reference/engine/classes/StarterPlayer.md) character properties.



	
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/explorer/Character-Model-Abilities.png)

	

	

	The abilities in a character's `Abilities` folder may vary, depending on which abilities you [enabled/disabled](#enable-ccl). Confirm available abilities and their valid attributes before you attempt to configure them via scripting.
	

	




<table>
<thead>
	<tr>
		<th>Ability</th>
		<th>Attributes</th>
	</tr>
</thead>
<tbody>
	<tr>
		<td>`Climbing`</td>
		<td>
		- `SpeedMultiplier` — Multiplier to the [ClimbController.MoveSpeedFactor](../../reference/engine/classes/ClimbController.md) property when character is climbing.
		</td>
	</tr>
	<tr>
		<td>`Crouching`</td>
		<td>
		- `SpeedMultiplier` — Multiplier to the [GroundController.MoveSpeedFactor](../../reference/engine/classes/GroundController.md) property when character is crouching.
		</td>
	</tr>
	<tr>
		<td>`Dead`</td>
		<td>
		- `BreakJointsOnDeath` — Corresponds to [Humanoid.BreakJointsOnDeath](../../reference/engine/classes/Humanoid.md).
		- `Health` — Corresponds to [Humanoid.Health](../../reference/engine/classes/Humanoid.md).
		- `MaxHealth` — Corresponds to [Humanoid.MaxHealth](../../reference/engine/classes/Humanoid.md).
		- `RequiresNeck` — Corresponds to [Humanoid.RequiresNeck](../../reference/engine/classes/Humanoid.md).
		</td>
	</tr>
	<tr>
		<td>`FallingDown`</td>
		<td></td>
	</tr>
	<tr>
		<td>`Freefall`</td>
		<td>
		- `SpeedMultiplier` — Multiplier to the [AirController.MoveSpeedFactor](../../reference/engine/classes/AirController.md) property when character is free‑falling. Note that the effect may be subtle when the character free‑falls for a very short duration.
		</td>
	</tr>
	<tr>
		<td>`GettingUp`</td>
		<td></td>
	</tr>
	<tr>
		<td>`Jumping`</td>
		<td>
		- `JumpHeight` — Corresponds to [Humanoid.JumpHeight](../../reference/engine/classes/Humanoid.md) and initializes from [StarterPlayer.CharacterJumpHeight](../../reference/engine/classes/StarterPlayer.md).
		- `JumpPower` — Corresponds to [Humanoid.JumpPower](../../reference/engine/classes/Humanoid.md) and initializes from [StarterPlayer.CharacterJumpPower](../../reference/engine/classes/StarterPlayer.md).
		- `UseJumpPower` — Corresponds to [Humanoid.UseJumpPower](../../reference/engine/classes/Humanoid.md) and initializes from [StarterPlayer.CharacterUseJumpPower](../../reference/engine/classes/StarterPlayer.md).
		</td>
	</tr>
	<tr>
		<td>`NoLocomotion`</td>
		<td></td>
	</tr>
	<tr>
		<td>`Running`</td>
		<td>
		- `SpeedMultiplier` — Multiplier to the [GroundController.MoveSpeedFactor](../../reference/engine/classes/GroundController.md) property when character is running.
		</td>
	</tr>
	<tr>
		<td>`Sitting`</td>
		<td></td>
	</tr>
	<tr>
		<td>`Slipping`</td>
		<td>
		- `MaxSlopeAngle` — Corresponds to [Humanoid.MaxSlopeAngle](../../reference/engine/classes/Humanoid.md).
		</td>
	</tr>
	<tr>
		<td>`Sprinting`</td>
		<td>
		- `SpeedMultiplier` — Multiplier to the [GroundController.MoveSpeedFactor](../../reference/engine/classes/GroundController.md) and [AirController.MoveSpeedFactor](../../reference/engine/classes/AirController.md) properties when character is sprinting.
		</td>
	</tr>
	<tr>
		<td>`Swimming`</td>
		<td>
		- `EnableFastRise` — Rise to surface more quickly by holding the jump input.
		- `SpeedMultiplier` — Multiplier to the [SwimController.MoveSpeedFactor](../../reference/engine/classes/SwimController.md) property when character is swimming.
		</td>
	</tr>
	<tr>
		<td>`Turning`</td>
		<td>
		- `UseLookDirectionInput` — Uses look-direction input instead of movement input to determine the character's facing direction.
		</td>
	</tr>
</tbody>
</table>

To set ability configurations for all characters through a script:

1.  Create a new server-side [Script](../../reference/engine/classes/Script.md) within [ServerScriptService](../../reference/engine/classes/ServerScriptService.md) and rename it to `AbilitiesScript`.
2.  Copy and paste the following code into the new script. This example multiplies the base movement speed for the `Running` ability by `2`. Feel free to adjust other ability attributes such as those described in the table above.

		```lua title="Script in ServerScriptService"
		local Players = game:GetService("Players")
		local AvatarAbilities = require("@rbx/AvatarAbilities")

		local function waitForAbilityConfiguration(character, abilityName, timeout)
			local deadline = time() + timeout
			while character.Parent and time() < deadline do
				local ability = AvatarAbilities.getAbilityConfigurationForCharacter(character, abilityName)
				if ability then
					return ability
				end
				task.wait()
			end
			return nil
		end

		local function onCharacterAdded(character)
			local running = waitForAbilityConfiguration(character, "Running", 10)
			if running then
				-- Double base movement speed
				running:SetAttribute("SpeedMultiplier", 2)
			end
		end

		local function onPlayerAdded(player)
			if player.Character then
				onCharacterAdded(player.Character)
			end
			player.CharacterAdded:Connect(onCharacterAdded)
		end

		Players.PlayerAdded:Connect(onPlayerAdded)
		for _, player in Players:GetPlayers() do
			onPlayerAdded(player)
		end
		```

### Controllers

In the CCL, a core [ControllerManager](../../reference/engine/classes/ControllerManager.md) instance within the character model, alongside child controllers such as a [GroundController](../../reference/engine/classes/GroundController.md), handle the physical simulation of the character and its interaction with the environment. Abilities then interact with the [ControllerManager](../../reference/engine/classes/ControllerManager.md) and its descendants to modify controller behaviors or switch between controllers.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/explorer/Character-Model-ControllerManager.png)

Properties for the [ControllerManager](../../reference/engine/classes/ControllerManager.md) and its controller descendants are summarized in the tables below, although these tables are not exhaustive; please consult the API [classes documentation](../../reference/engine/classes.md) for additional property options.





### ControllerManager


<table>
<thead>
	<tr>
		<th>Property</th>
		<th>Description</th>
	</tr>
</thead>
<tbody>
	<tr>
		<td>[BaseMoveSpeed](../../reference/engine/classes/ControllerManager.md)</td>
		<td>The **base** linear movement speed used by all controllers. Controllers individually customize movement speed through their `MoveSpeedFactor` property.</td>
	</tr>
	<tr>
		<td>[BaseTurnSpeed](../../reference/engine/classes/ControllerManager.md)</td>
		<td>The **base** angular turning speed used by all controllers to align the character to face the desired direction. Some controllers individually customize turn speed through their `TurnSpeedFactor` property.</td>
	</tr>
	<tr>
		<td>[UpDirection](../../reference/engine/classes/ControllerManager.md)</td>
		<td>[Vector3](../../reference/engine/datatypes/Vector3.md) which indicates the upward-facing vector for the [ControllerManager.RootPart](../../reference/engine/classes/ControllerManager.md).</td>
	</tr>
</tbody>
</table>





### Individual Controllers


<table>
<thead>
	<tr>
		<th>Controller</th>
		<th>Properties</th>
	</tr>
</thead>
<tbody>
	<tr>
		<td>[GroundController](../../reference/engine/classes/GroundController.md)</td>
		<td>
		- [MoveSpeedFactor](../../reference/engine/classes/GroundController.md) — Multiplier factor for the [ControllerManager.BaseMoveSpeed](../../reference/engine/classes/ControllerManager.md) property while character is on the ground.
		- [AccelerationTime](../../reference/engine/classes/GroundController.md) and [DecelerationTime](../../reference/engine/classes/GroundController.md) — Time in seconds for character to accelerate to full speed and decelerate to full stop, respectively.
		- [TurnSpeedFactor](../../reference/engine/classes/GroundController.md) — Multiplier factor for the [ControllerManager.BaseTurnSpeed](../../reference/engine/classes/ControllerManager.md) property (max angular velocity of a turn while character is on the ground).
		</td>
	</tr>
	<tr>
		<td>[AirController](../../reference/engine/classes/AirController.md)</td>
		<td>
		- [MoveSpeedFactor](../../reference/engine/classes/AirController.md) — Multiplier factor for the [ControllerManager.BaseMoveSpeed](../../reference/engine/classes/ControllerManager.md) property while character is in the air.
		- [MoveMaxForce](../../reference/engine/classes/AirController.md) and [TurnMaxTorque](../../reference/engine/classes/AirController.md) — How quickly the character can accelerate and change direction in the air.
		- [TurnSpeedFactor](../../reference/engine/classes/AirController.md) — Multiplier factor for the [ControllerManager.BaseTurnSpeed](../../reference/engine/classes/ControllerManager.md) property (max angular velocity of a turn while character is in the air).
		</td>
	</tr>
	<tr>
		<td>[ClimbController](../../reference/engine/classes/ClimbController.md)</td>
		<td>
		- [MoveSpeedFactor](../../reference/engine/classes/ClimbController.md) — Multiplier factor for the [ControllerManager.BaseMoveSpeed](../../reference/engine/classes/ControllerManager.md) property while character is climbing.
		</td>
	</tr>
	<tr>
		<td>[SwimController](../../reference/engine/classes/SwimController.md)</td>
		<td>
		- [MoveSpeedFactor](../../reference/engine/classes/SwimController.md) — Multiplier factor for the [ControllerManager.BaseMoveSpeed](../../reference/engine/classes/ControllerManager.md) property while character is swimming.
		- [PitchMaxTorque](../../reference/engine/classes/SwimController.md) — The maximum torque used to rotate on the local **X** axis to the desired pitch orientation.
		- [RollMaxTorque](../../reference/engine/classes/SwimController.md) — The maximum torque applied to rotate on the local **Z** axis to the desired roll orientation.
		</td>
	</tr>
</tbody>
</table>






To set controller configurations for all characters through a script:

1.  Create a new server-side [Script](../../reference/engine/classes/Script.md) within [ServerScriptService](../../reference/engine/classes/ServerScriptService.md) and rename it to `ControllerScript`.
2.  Copy and paste the following code into the new script. This example increases ground‑based moving/turning speed as well adds a slight acceleration and deceleration time. Feel free to adjust other properties such as those described in the tables above or for each class as documented ([ControllerManager](../../reference/engine/classes/ControllerManager.md); [GroundController](../../reference/engine/classes/GroundController.md); [AirController](../../reference/engine/classes/AirController.md); [ClimbController](../../reference/engine/classes/ClimbController.md); [SwimController](https://create.roblox.com/docs/reference/engine/classes/SwimController.md%29).

```lua title="Script in ServerScriptService"
local Players = game:GetService("Players")
local AvatarAbilities = require("@rbx/AvatarAbilities")

local function waitForAbilityConfiguration(character, abilityName, timeout)
	local deadline = time() + timeout
	while character.Parent and time() < deadline do
		local ability = AvatarAbilities.getAbilityConfigurationForCharacter(character, abilityName)
		if ability then
			return ability
		end
		task.wait()
	end
	return nil
end

local function waitForChildOfClass(parent, className, timeout)
	local deadline = time() + timeout
	local child = parent:FindFirstChildOfClass(className)
	while not child and parent.Parent and time() < deadline do
		task.wait()
		child = parent:FindFirstChildOfClass(className)
	end
	return child
end

local function onCharacterAdded(character)
	-- Running provisions the ground controller when it registers
	if not waitForAbilityConfiguration(character, "Running", 10) then
		return
	end

	local controllerManager = waitForChildOfClass(character, "ControllerManager", 10)
	if controllerManager then
		local groundController = waitForChildOfClass(controllerManager, "GroundController", 10)
		if groundController then
			-- Double the move and turn speeds
			groundController.MoveSpeedFactor *= 2
			groundController.TurnSpeedFactor *= 2
			-- Add slight acceleration and deceleration
			groundController.AccelerationTime = 0.2
			groundController.DecelerationTime = 0.4
		end
	end
end

local function onPlayerAdded(player)
	if player.Character then
		onCharacterAdded(player.Character)
	end
	player.CharacterAdded:Connect(onCharacterAdded)
end

Players.PlayerAdded:Connect(onPlayerAdded)
for _, player in Players:GetPlayers() do
	onPlayerAdded(player)
end
```

Related: [Subject index](../../../Indexes/characters.md) · [Reference home](../../../INDEX.md)
