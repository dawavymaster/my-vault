---
title: StarterPlayer — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/StarterPlayer.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StarterPlayer.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# StarterPlayer

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StarterPlayer.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A service which allows the defaults of properties in the [Player](Player.md) object
to be set.


A service which allows the defaults of properties in the [Player](Player.md) object
to be set. When a player enters the server, each property of the player object
is set to the current value of the corresponding property in
[StarterPlayer](StarterPlayer.md).

Additionally, you may add four objects to this service:

- A [StarterPlayerScripts](StarterPlayerScripts.md) instance with scripts that run once for each
  player.
- A [StarterCharacterScripts](StarterCharacterScripts.md) instance with scripts to add to each
  player's character every time they spawn.
- A [Humanoid](Humanoid.md) instance named `StarterHumanoid` which will be used as
  the default humanoid for each player's character.
- A [Model](Model.md) instance named `StarterCharacter` which will be used as the
  character model for all players.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "Service"]

**Memory Category:** Instances

## Properties

### StarterPlayer.AllowCustomAnimations

Describes the current game's permission levels regarding custom avatar
animations from the website.


This property describes the current game's permission levels regarding
custom avatar [Animations](Animation.md) from the website.

As such, this value cannot be changed from within the game. It can only be
changed by changing the game's permission levels within the game's
setting's page on the website.

This property is not intended for use in the game.


**Type:** boolean

**Tags:** ["Hidden"]

**Security:** {"read": "None", "write": "RobloxScriptSecurity"}

**Thread Safety:** ReadSafe

**Category:** Character

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Players"]

### StarterPlayer.AutoJumpEnabled

Sets whether the character will automatically jump when hitting an
obstacle on a mobile device.


This property sets whether the character will automatically jump when
hitting an obstacle on a mobile device.

This property is copied from the [StarterPlayer](StarterPlayer.md) to a [Player](Player.md)
when they join the game. Following that. the value of this property is
copied to [Humanoid.AutoJumpEnabled](Humanoid.md) property of the character's
[Humanoid](Humanoid.md) on spawn. In other words, it is possible to set the
auto-jump behavior on a per-character, per-player and per-game basis using
these three properties.


**Code Samples:** ["Auto-Jump-Toggle"]

**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Mobile

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Players"]

### StarterPlayer.AvatarJointUpgrade

Controls whether avatars spawn with [AnimationConstraint](AnimationConstraint.md) joints for
physical simulation.


This property controls the rollout state of new
[AnimationConstraint](AnimationConstraint.md) joints in avatars. When disabled, avatars
spawn with legacy [Motor6Ds](Motor6D.md) connecting their limbs. When
enabled, avatars spawn with
[AnimationConstraints](AnimationConstraint.md) and
[BallSocketConstraints](BallSocketConstraint.md) connecting their limbs.
This makes it easier to write scripts that enable physical simulation,
like arm strength and ragdoll falling down.


**Type:** RolloutState

**Tags:** ["NotReplicated"]

**Security:** {"read": "RobloxScriptSecurity", "write": "RobloxScriptSecurity"}

**Thread Safety:** ReadSafe

**Category:** Character

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Players"]

### StarterPlayer.CameraMaxZoomDistance

The maximum distance the player's default camera is allowed to zoom out in
studs.


This property sets the maximum distance in studs the camera can be from
the character with the default cameras.

This property sets the default value of
[Player.CameraMaxZoomDistance](Player.md) for each player who joins the game.
If this value is set to a lower value than
[StarterPlayer.CameraMinZoomDistance](StarterPlayer.md) it will be increased to
CameraMinZoomDistance.


**Code Samples:** ["setting-camera-zoom-distance"]

**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Camera

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Players"]

### StarterPlayer.CameraMinZoomDistance

The minimum distance in studs the player's default camera is allowed to
zoom in.


This property sets the minimum distance in studs the camera can be from
the character with the default cameras.

This property sets the default value of
[Player.CameraMinZoomDistance](Player.md) for each player who joins the game.
If this value is set to a higher value than
[StarterPlayer.CameraMaxZoomDistance](StarterPlayer.md) it will be decreased to
CameraMaxZoomDistance.


**Code Samples:** ["setting-camera-zoom-distance"]

**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Camera

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Players"]

### StarterPlayer.CameraMode

Changes the default camera's mode to either first or third person.


Sets the default value for [Player.CameraMode](Player.md) for each player in
the game. The camera has two modes:

#### First Person

In first person mode, the player's camera is zoomed all the way in. Unless
there is a visible GUI present with the [GuiButton.Modal](GuiButton.md) property
set to `true`, the mouse will be locked and the user's camera will turn as
the mouse moves.

#### Third Person

In third person mode (default), the character can be seen in the camera.
While in third person mode on Roblox:

- You may right-click and drag to rotate your camera, or use the arrow
  keys at the bottom right-hand corner of the screen.
- When you move your mouse, your camera does not change (unless you move
  the mouse to the end of the screen).
- When you press any of the arrow keys, the user's character will face in
  the corresponding arrow key's direction.
- You can zoom in and out freely.


**Code Samples:** ["playing-in-first-person"]

**Type:** CameraMode

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Camera

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Players"]

### StarterPlayer.CharacterBreakJointsOnDeath

Determines the starting value of [Humanoid.BreakJointsOnDeath](Humanoid.md) for
[Player.Character](Player.md).


This property determines the starting value of
[Humanoid.BreakJointsOnDeath](Humanoid.md) for a player's
[Player.Character](Player.md).

Note that [AvatarJointUpgrade](StarterPlayer.md) must
be enabled for this property to take effect.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Character

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Players"]

### StarterPlayer.CharacterJumpHeight

Determines the starting value of [Humanoid.JumpHeight](Humanoid.md) for
[Player.Character](Player.md).


This property determines the starting value of [Humanoid.JumpHeight](Humanoid.md)
for a player's [Player.Character](Player.md) in studs, with a default of `7.2`.

This property is only visible in the **Properties** window If
[CharacterUseJumpPower](StarterPlayer.md) is set
to `false`, as it would not be relevant otherwise.

Since this property is only relevant for characters being spawned in the
future, changing it will not change any existing player characters.
Changes to this property will only take effect when a player respawns.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Character Jump Settings

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Players"]

### StarterPlayer.CharacterJumpPower

Determines the starting value of [Humanoid.JumpPower](Humanoid.md) for
[Player.Character](Player.md).


This property determines the starting value of [Humanoid.JumpPower](Humanoid.md)
for a player's [Player.Character](Player.md), with a default of `50`, minimum
of `0`, and maximum of `1000`.

This property is only visible in the **Properties** window If
[CharacterUseJumpPower](StarterPlayer.md) is set
to `true`, as it would not be relevant otherwise.

Since this property is only relevant for characters being spawned in the
future, changing it will not change any existing player characters.
Changes to this property will only take effect when a player respawns.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Character Jump Settings

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Players"]

### StarterPlayer.CharacterMaxSlopeAngle

Determines the starting value of [Humanoid.MaxSlopeAngle](Humanoid.md) for
[Player.Character](Player.md).


This property determines the starting value of
[Humanoid.MaxSlopeAngle](Humanoid.md) for a player's [Player.Character](Player.md) in
degrees. It defaults to `89`, so humanoids can climb pretty much any slope
they want by default.

Since this property is only relevant for characters being spawned in the
future, changing it will not change any existing player characters.
Changes to this property will only take effect when a player respawns.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Character

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Players"]

### StarterPlayer.CharacterUseJumpPower

Determines the starting state of [Humanoid.UseJumpPower](Humanoid.md) for
[Player.Character](Player.md).


This property determines the starting value of
[Humanoid.UseJumpPower](Humanoid.md) for a player's [Player.Character](Player.md).
Toggling it will change which property is visible in the **Properties**
window ([CharacterJumpHeight](StarterPlayer.md) if
`false` or [CharacterJumpPower](StarterPlayer.md) if
`true`). Defaults to `true`.

Since this property is only relevant for characters being spawned in the
future, changing it will not change any existing player characters.
Changes to this property will only take effect when a player respawns.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Character Jump Settings

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Players"]

### StarterPlayer.CharacterWalkSpeed

Determines the starting value of [Humanoid.WalkSpeed](Humanoid.md) for
[Player.Character](Player.md).


This property determines the starting value of [Humanoid.WalkSpeed](Humanoid.md)
for a player's [Player.Character](Player.md) with a default of `16`.

Since this property is only relevant for characters being spawned in the
future, changing it will not change any existing player characters.
Changes to this property will only take effect when a player respawns.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Character

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Players"]

### StarterPlayer.ClassicDeath

Controls whether the character uses the classic death behavior when the
Humanoid's health reaches zero.


When enabled, the character uses the classic death behavior (joints break
apart and parts scatter). When disabled, characters spawn with
[Humanoid.BreakJointsOnDeath](Humanoid.md) = `false`, and will ragdoll when they
die.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Character

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Players"]

### StarterPlayer.CreateDefaultPlayerModule

Controls how the default player module and related scripts are handled.


This property is only visible when
[Workspace.PlayerScriptsUseInputActionSystem](Workspace.md) is enabled. When set
to `true` (default), the `PlayerModule` injection point occurs at
[StarterPlayer](StarterPlayer.md). When set to `false`, the default camera and control
scripts will not be added to the place.


**Type:** boolean

**Security:** {"read": "RobloxScriptSecurity", "write": "RobloxScriptSecurity"}

**Thread Safety:** ReadSafe

**Category:** Controls

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Players"]

### StarterPlayer.DevCameraOcclusionMode

Sets how the default camera handles objects between the camera and the
player.


Defines how the default camera scripts handle objects between the camera
and the camera subject. Applies to all players as they join the experience
and can't be changed for individual players.

The default value is [Zoom](../enums/DevCameraOcclusionMode.md) (0). See
[DevCameraOcclusionMode](../enums/DevCameraOcclusionMode.md) for a list of available modes.


**Type:** DevCameraOcclusionMode

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Camera

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Players"]

### StarterPlayer.DevComputerCameraMovementMode

Lets you overwrite the player's camera mode on a computer.


This property lets you overwrite the player's camera mode on a computer.

If set to [UserChoice](../enums/DevComputerCameraMovementMode.md), the player's
camera movement mode will be determined by whatever they set in the
experience's settings. Otherwise, the mode will be set based on this
property.

This property does not affect players who are not on a computer.


**Type:** DevComputerCameraMovementMode

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Camera

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Players"]

### StarterPlayer.DevComputerMovementMode

Lets you overwrite the player's movement mode on a computer.


This property lets you overwrite the player's movement mode on a computer.

If set to [UserChoice](../enums/DevComputerMovementMode.md), the player's movement
mode will be determined by whatever they set in the experience's settings.
Otherwise, the mode will be set based on this property.

This property does not affect players who are not on a computer.


**Type:** DevComputerMovementMode

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Controls

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Players"]

### StarterPlayer.DevTouchCameraMovementMode

Lets you overwrite the player's camera mode on a touch-enabled device.


This property lets you overwrite the player's camera mode on a
touch-enabled device.

If set to [UserChoice](../enums/DevTouchCameraMovementMode.md), the player's
camera movement mode will be determined by whatever they set in the
experience's settings. Otherwise, the mode will be set based on this
property.

This property does not affect players who are not on a touch-enabled
device.


**Type:** DevTouchCameraMovementMode

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Camera

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Players"]

### StarterPlayer.DevTouchMovementMode

Lets you overwrite the player's movement mode on a touch-enabled device.


Lets you overwrite the player's movement mode on a touch-enabled device.

If set to [UserChoice](../enums/DevTouchMovementMode.md), the player's movement
mode will be determined by whatever they set in the experience's settings.
Otherwise, the mode will be set based on this property.

This property does not affect players who are not on a touch-enabled
device.


**Type:** DevTouchMovementMode

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Controls

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Players"]

### StarterPlayer.EnableDynamicHeads

Sets the use of dynamic heads. When true, enables the use of avatar heads
with facial animation data.


Sets the use of dynamic heads. When true, enables the use of avatar heads
with facial animation data.


**Type:** LoadDynamicHeads

**Tags:** ["NotScriptable"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Character

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Players"]

### StarterPlayer.EnableMouseLockOption

Determines if a player can toggle mouse lock by default.


This property determines if a player can toggle mouse lock by default.

Mouselock will lock the player's cursor to the center of the screen.
Moving the mouse will rotate the [Camera](Camera.md) and [Player](Player.md) will
move relative to the current rotation of the camera.

This property sets the value of [Player.DevEnableMouseLock](Player.md).

Note that shift-lock related APIs are in the process of being deprecated,
so it's recommended to use [UserInputService.MouseBehavior](UserInputService.md) instead
to lock the mouse.


**Code Samples:** ["enabling-a-player-s-mouse-lock"]

**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Controls

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Players"]

### StarterPlayer.HealthDisplayDistance

Sets the distance at which this player will see other [Humanoid](Humanoid.md)
health bars. If set to 0, the health bars will not be displayed.


This property sets the distance in studs at which this player will see
other [Humanoid](Humanoid.md) health bars. If set to 0, the health bars will not
be displayed. This property is set to 100 studs by default.

To change the display distance for a player once they join the game, you
can set the [Player.HealthDisplayDistance](Player.md) property.

If a [Humanoid](Humanoid.md) health bar is visible, you can set the display type
using [Humanoid.DisplayDistanceType](Humanoid.md).


**Code Samples:** ["hiding-player-health-and-names"]

**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Players"]

### StarterPlayer.LoadCharacterAppearance

Whether or not the appearance of a player's character should be loaded.


This property sets whether or not the appearance of a player's character
should be loaded.

Setting this to `false` results in the player having no clothes (including
hats), body colors, body packages or anything else related to the
appearance of the player's avatar. By default, this property is set to
`true`.

Setting this to `true` results in the player loading the appearance
corresponding to the player's [Player.CharacterAppearanceId](Player.md).

If [Player:LoadCharacterWithHumanoidDescriptionAsync()](Player.md) is used, it
can be advantageous to set [StarterPlayer.LoadCharacterAppearance](StarterPlayer.md)
to false as the player's avatar is not required as all asset IDs to equip
on the character will come from the passed in [HumanoidDescription](HumanoidDescription.md).


**Code Samples:** ["disabling-a-player-s-appearance"]

**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Character

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Players"]

### StarterPlayer.LoadCharacterLayeredClothing 

Indicates whether characters spawning into an experience will have layered
clothing accessories equipped on them.


Indicates whether characters spawning into an experience will have layered
clothing accessories equipped on them (Although
[Workspace.MeshPartHeadsAndAccessories](Workspace.md) also need to be enabled in
the [Workspace](https://create.roblox.com/docs/reference/engine/classes/Workspace.md%29).

This property also gates the [WrapLayer.AutoSkin](WrapLayer.md) feature. When set
to `Disabled`, the automatic skinning transfer pipeline for WrapLayers
does not run, and [WrapLayer.AutoSkin](WrapLayer.md) has no effect. For more
information, see
[Automatic Skinning Transfer](../../../avatar/automatic-skinning-transfer.md).


**Type:** LoadCharacterLayeredClothing

**Tags:** ["NotReplicated", "NotScriptable"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Character

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Players"]

### StarterPlayer.LuaCharacterController

Sets the character controller mode used by the player's character.


Determines which character controller implementation drives the player's
character movement. Accepts a value from [CharacterControlMode](../enums/CharacterControlMode.md):
`Default`, `Legacy`, `NoCharacterController`, or `LuaCharacterController`.


**Type:** CharacterControlMode

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Controls

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Players"]

### StarterPlayer.NameDisplayDistance

Sets the distance at which this player will see other [Humanoid](Humanoid.md)
names.


Sets the distance at which this player will see other [Humanoid](Humanoid.md)
names. If set to `0`, names are hidden. This property is set to `100`
studs by default.

To change the display distance for a player once they join the game, you
can set the [Player.NameDisplayDistance](Player.md) property.

If a [Humanoid](Humanoid.md) name is visible, you can set the display type using
[Humanoid.DisplayDistanceType](Humanoid.md).


**Code Samples:** ["hiding-player-health-and-names"]

**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Players"]

### StarterPlayer.UserEmotesEnabled

Determines if user-owned emotes are loaded when loading avatars.


This property determines if user-owned emotes are loaded when loading
avatars. Setting this property to `false` disables loading. Developers can
set the property in Studio directly.

When emote loading is disabled, the emotes UI will still work as long as
developers choose to use the emotes feature by adding emotes within their
game.

See also [Avatar Emotes](../../../characters/emotes.md), an article
detailing how to control, customize, and play avatar emotes.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Character

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Players"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20Q-S.md#starterplayer) — 26 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
