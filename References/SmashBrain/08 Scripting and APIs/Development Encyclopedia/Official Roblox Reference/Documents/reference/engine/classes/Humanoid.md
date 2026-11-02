---
title: Humanoid — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/Humanoid.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Humanoid.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Humanoid

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Humanoid.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A special object that gives models the functionality of a character.


The Humanoid is a special object that gives models the functionality of a
character. It grants the model with the ability to physically walk around and
interact with various components of a Roblox experience. Humanoids are always
parented inside of a [Model](Model.md), and the model is expected to be an
assembly of [BasePart](BasePart.md) and [Motor6D](Motor6D.md); the root part of the
assembly is expected to be named `HumanoidRootPart`. It also expects a part
named `Head` to be connected to the character's torso part, either directly or
indirectly. By default, there are two official types of character rigs
supplied by Roblox, each with their own set of rules:

## R6

- A basic character rig that uses 6 parts for limbs.
- The `Head` part must be attached to a part named `Torso`, or the Humanoid
  will die immediately.
- BodyPart appearances are applied using [CharacterMesh](CharacterMesh.md) objects.
- Certain properties, such as [Humanoid.LeftLeg](Humanoid.md) and
  [Humanoid.RightLeg](Humanoid.md), only work with R6.

## R15

- More complex than R6, but also far more flexible and robust.
- Uses 15 parts for limbs.
- The `Head` part must be attached to a part named `UpperTorso` or the
  Humanoid will die immediately.
- BodyPart appearances have to be assembled directly.
- Can be dynamically rescaled by using special [NumberValue](NumberValue.md) objects
  parented inside of the Humanoid.
- The Humanoid will automatically create [Vector3Value](Vector3Value.md) objects named
  `OriginalSize` inside of each limb.
- If a NumberValue is parented inside of the Humanoid and is named one of the
  following, it will be used to control the scaling functionality:
  - BodyDepthScale
  - BodyHeightScale
  - BodyWidthScale
  - HeadScale


**Inherits:** [Instance](Instance.md)

**Memory Category:** Instances

**Code Samples:** ["Walking-Camera-Bobble-Effect"]

## Properties

### Humanoid.AutoJumpEnabled

Sets whether the character will automatically jump when they hit an
obstacle as a player on a mobile device.


AutoJumpEnabled sets whether or not the [Humanoid](Humanoid.md) will attempt to
automatically jump over an obstacle it is walking towards.

Currently, this property only works when the following conditions are
true:

- The Humanoid's character model is the [Player.Character](Player.md) of a
  [Player](Player.md).
- The Player in question is using touch controls.

When a player's character spawns, the property's value matches the
player's [Player.AutoJumpEnabled](Player.md) property - which in turn matches
the [StarterPlayer.AutoJumpEnabled](StarterPlayer.md) property.


**Code Samples:** ["Auto-Jump-Toggle"]

**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Jump Settings

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarBehavior"]

**Simulationaccess:** true

### Humanoid.AutomaticScalingEnabled

When Enabled, AutomaticScalingEnabled causes the size of the character to
change in response to the values in the humanoid's child scale values
changing.


The Humanoid has six child scale values including `BodyDepthScale`,
`BodyHeightScale`, `BodyProportionScale`, `BodyTypeScale`,
`BodyWidthScale`, `HeadScale`. Changing the value of any of these causes
the character's body parts and accessories to change size, but only if
`AutomaticScalingEnabled` is true.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Game

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

### Humanoid.AutoRotate

AutoRotate sets whether or not the Humanoid will automatically rotate to
face in the direction they are moving in.


The AutoRotate property describes whether or not the Humanoid will
automatically rotate to face in the direction they are moving. When set to
true, the character model will gradually turn to face their movement
direction as the Humanoid walks around. When set to false, the character
model will remain fixated in its current rotation, unless a rotating force
is applied to the _HumanoidRootPart_.

If the character model happens to be the character of a player, then the
behavior of the Humanoid's rotation is influenced by the UserGameSetting's
RotateType property.

When the AutoRotate property is set to true, the RotateType property has
the following effects on the Humanoid's rotation:

<table>
	<thead>
		<tr>
			<th>RotationType</th>
			<th>Behavior</th>
			<th>Context</th>
		</tr>
	</thead>
	<tbody>
		<tr>
			<td>MovementRelative</td>
			<td></td>
			<td></td>
		</tr>
		<tr>
			<td>CameraRelative</td>
			<td>Character will rotate to face in the direction of the camera.</td>
			<td>Player has their camera zoomed into first-person, or they are in shift-lock mode.</td>
		</tr>
	</tbody>
</table>


**Code Samples:** ["AutoRotate"]

**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Control

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarBehavior"]

**Simulationaccess:** true

### Humanoid.BreakJointsOnDeath

Determines whether the humanoid's joints break when in the
[HumanoidStateType.Dead](../enums/HumanoidStateType.md) state.


Determines whether the humanoid's joints break when in the
[HumanoidStateType.Dead](../enums/HumanoidStateType.md) state. Defaults to true.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarBehavior"]

### Humanoid.CameraOffset

An offset applied to the Camera's subject position when its CameraSubject
is set to this Humanoid.


The CameraOffset property specifies an offset to the camera's subject
position when its [Camera.CameraSubject](Camera.md) is set to this
[Humanoid](Humanoid.md).

The offset is applied in object-space, relative to the orientation of the
Humanoid's _HumanoidRootPart_. For example, an offset [Vector3](../datatypes/Vector3.md)
value of _(0, 10, 0)_ offsets the player's camera to 10 studs above the
player's humanoid.


**Code Samples:** ["Walking-Camera-Bobble-Effect"]

**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["AvatarBehavior"]

### Humanoid.CollisionType

Selects the [HumanoidCollisionType](../enums/HumanoidCollisionType.md) for R15 and Rthro non-player
characters.


This property selects the [HumanoidCollisionType](../enums/HumanoidCollisionType.md) for R15 and Rthro
non-player characters.


**Type:** HumanoidCollisionType

**Tags:** ["Deprecated"]

**Security:** {"read": "None", "write": "PluginSecurity"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

### Humanoid.DisplayDistanceType

Controls the distance behavior of the humanoid's name and health display.


The **DisplayDistanceType** property controls the distance behavior of the
humanoid's name and health display. This property is set using the
[HumanoidDisplayDistanceType](../enums/HumanoidDisplayDistanceType.md) enum with three available values, each
with their own set of rules:

- When set to [Viewer](../enums/HumanoidDisplayDistanceType.md), the humanoid sees
  the name/health of other humanoids within range of its own
  `NameDisplayDistance` and `HealthDisplayDistance`.
- When set to [Subject](../enums/HumanoidDisplayDistanceType.md), the humanoid
  takes **full control** over its own name and health display through its
  `NameDisplayDistance` and `HealthDisplayDistance` values.
- When set to [None](../enums/HumanoidDisplayDistanceType.md), the humanoid's name
  and health bar do not appear under any circumstances.

See
[Character Name/Health Display](../../../characters/name-health-display.md)
for an in-depth guide on controlling the appearance of character names and
health bars.


**Code Samples:** ["displaying-a-humanoid-s-health-and-name"]

**Type:** HumanoidDisplayDistanceType

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

### Humanoid.DisplayName

Sets the text of a Humanoid, displayed above their head.


`DisplayName` is a property that determines the Humanoid's name display
when visible. By default, a new Humanoid will have the value of an empty
string. If `DisplayName` is an empty string, the humanoid's name display
will default to the humanoid's parent's name property.

#### Player Character Loading

When players load their character, either automatically or through the use
of [LoadCharacterAsync()](Player.md), the Humanoid
that is created by the engine will have its `DisplayName` property set to
the player's `DisplayName` property.

#### StarterCharacter and StarterHumanoid

When a [Humanoid](Humanoid.md) named `StarterHumanoid` is parented to
[StarterPlayer](StarterPlayer.md), or when a Humanoid is present in a Model named
`StarterCharacter`, the DisplayName property will be respected when
Characters are loaded by Players in the game. The engine will only
override the `DisplayName` property of the Humanoid with the `DisplayName`
property of the player if the [Humanoid.DisplayName](Humanoid.md) of
`StarterHumanoid` is an empty string.


**Type:** string

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

### Humanoid.EvaluateStateMachine

Used to disable the internal physics and state machine of the Humanoid.


Used to disable the internal physics and state machine of the `Humanoid`.

#### What does turning this off do?

- **No forces** - The humanoid will not apply forces to any of its parts.
  The humanoid will not move the character in any way.
- **No sensors** - The humanoid will not run any spatial queries to detect
  floors, ladders, or other obstacles (such as auto-jump).
- **No collision changes** - The humanoid will not alter the collision
  state of any of the character parts. By default, only the torso and head
  have [Part.CanCollide](Part.md) enabled.
- **No state transitions or replication** - The humanoid will not
  automatically update its state. You can still set humanoid state with a
  script, but it will not automatically replicate.

#### What does turning this off **not** do?

- **State events** - If manually setting humanoid states, the events for
  each of the humanoid's states and
  [StateChanged](Humanoid.md) will still fire, which means
  the Animate script will still receive them and animate the character
  based on its current humanoid state.
- **Appearance** - [HumanoidDescription](HumanoidDescription.md), clothes, accessories and
  other humanoid rendering behavior.
- **Camera and player scripts** - The humanoid is still linked to
  [Players](Players.md) and camera scripts, which ensures the camera will
  continue to follow the [Humanoid.RootPart](Humanoid.md).
- **Player input handling** - The [Humanoid.MoveDirection](Humanoid.md) property
  will still be updated via the [Humanoid:Move()](Humanoid.md) function and
  [PlayerScripts](PlayerScripts.md) for input.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarBehavior"]

**Simulationaccess:** true

### Humanoid.FloorMaterial

Describes the [Material](../enums/Material.md) that the [Humanoid](Humanoid.md) is currently
standing on. If the [Humanoid](Humanoid.md) isn't standing on anything, the value
of this property will be _Air_.


This is a read-only property that describes the [Material](../enums/Material.md) the
[Humanoid](Humanoid.md) is currently standing on. It works with both regular
[Parts](BasePart.md) and [Terrain](Terrain.md) voxels.

The code sample below demonstrates how to listen to when this property
changes using [Object:GetPropertyChangedSignal()](Object.md). When the material
the humanoid is standing on changes, it will print a message indicating
the new material being stood on.

```lua
local Humanoid = route.to.humanoid

Humanoid:GetPropertyChangedSignal("FloorMaterial"):Connect(function()
	print("New value for FloorMaterial: " .. tostring(Humanoid.FloorMaterial))
end)
```

#### Caveats

- When the [Humanoid](Humanoid.md) is not standing on a floor, the value of this
  property will be set to _Air_.
  - This occurs because Enum properties cannot have an empty value.
  - This can cause some confusion if a part has its material is set to
    Air, though in practice, parts are not supposed to use that material
    in the first place.
- The character model of the [Humanoid](Humanoid.md) must be able to collide with
  the floor, or else it will not be detected.
  - You cannot test if the [Humanoid](Humanoid.md) is swimming with this
    property. You should instead use its [Humanoid:GetState()](Humanoid.md)
    function.


**Type:** Material

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Control

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["AvatarBehavior"]

**Simulationaccess:** true

### Humanoid.Health

Describes the current health of the Humanoid on the range [0,
[Humanoid.MaxHealth](Humanoid.md)].


This property represents the current health of the [Humanoid](Humanoid.md). The
value is restricted to the range between 0 and
[MaxHealth](Humanoid.md). If the humanoid is dead, this
property is continually set to 0.

Note that the [TakeDamage()](Humanoid.md) function may be
used to subtract from [Health](Humanoid.md) instead of setting
the property directly.

#### Health Regeneration

By default, a passive health regeneration script is automatically inserted
into humanoids. This causes non-dead player characters to regenerate 1% of
[MaxHealth](Humanoid.md) each second. To disable this
regeneration behavior, add an empty [Script](Script.md) named **Health** to
[StarterCharacterScripts](StarterCharacterScripts.md).

#### Health Bar Display

When [Health](Humanoid.md) is less than
[MaxHealth](Humanoid.md), a health bar is displayed
in-experience. The display behavior of the health bar is dependent on the
[HealthDisplayDistance](Humanoid.md) and
[HealthDisplayType](Humanoid.md).

See
[Character Name/Health Display](../../../characters/name-health-display.md)
for an in-depth guide on controlling the appearance of character names and
health bars.

#### Death

When the value of the character's health reaches 0, the [Humanoid](Humanoid.md)
automatically transitions to the [HumanoidStateType.Dead](../enums/HumanoidStateType.md) state. In
this state, [Health](Humanoid.md) is locked to 0; however, there
is no error or warning for setting the [Health](Humanoid.md) of a
dead humanoid to a positive nonzero value.


**Type:** float

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Game

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["AvatarBehavior"]

### Humanoid.HealthDisplayDistance

Used in conjunction with the
[DisplayDistanceType](Humanoid.md) property to
control the distance from which a humanoid's health bar can be seen.


This property is a number used in conjunction with the
[DisplayDistanceType](Humanoid.md) property to
control the distance from which a humanoid's health bar can be seen.

See
[Character Name/Health Display](../../../characters/name-health-display.md)
for an in-depth guide on controlling the appearance of character names and
health bars.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

### Humanoid.HealthDisplayType

Controls when the humanoid's health bar is allowed to be displayed.


This property controls when a humanoid's health bar is allowed to be
displayed. By default, this property is set to
[DisplayWhenDamaged](../enums/HumanoidHealthDisplayType.md), which makes the
health bar only display when a humanoid's [Health](Humanoid.md)
is less than its [MaxHealth](Humanoid.md). It can also be set
to [AlwaysOn](../enums/HumanoidHealthDisplayType.md), which makes the health bar
always display, or [AlwaysOff](../enums/HumanoidHealthDisplayType.md), which
prevents it from ever displaying.

Note that this property functions independently of the humanoid's
[HealthDisplayDistance](Humanoid.md) property
which is responsible for making the health bar fade out at certain
distances. If `Humanoid.HealthDisplayType|HealthDisplayType` is set to
[AlwaysOn](../enums/HumanoidHealthDisplayType.md), it will still fade out
depending the how
[HealthDisplayDistance](Humanoid.md) is
configured.

See
[Character Name/Health Display](../../../characters/name-health-display.md)
for an in-depth guide on controlling the appearance of character names and
health bars.


**Type:** HumanoidHealthDisplayType

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

### Humanoid.HipHeight

Determines the distance off the ground the [Humanoid.RootPart](Humanoid.md)
should be.


Determines the distance (in studs) off the ground the
[RootPart](Humanoid.md) should be when the humanoid is
standing. The [RigType](Humanoid.md) influences the way this
property behaves.

For R15 rigs, a suitable hip height is preset to ensure the height of the
[RootPart](Humanoid.md) is correct. The height of the legs is
not used. The overall height of the humanoid can be described in the
following formula:

```lua
Height = (0.5 * RootPart.Size.Y) + HipHeight
```

For R6 rigs, [HipHeight](Humanoid.md) instead describes a
relative offset. The overall height of the humanoid can be described in
the following formula:

```lua
Height = LeftLeg.Size.Y + (0.5 * RootPart.Size.Y) + HipHeight
```


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Game

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

**Simulationaccess:** true

### Humanoid.Jump

If `true`, the [Humanoid](Humanoid.md) jumps with an upwards force.


If `true`, the [Humanoid](Humanoid.md) jumps with an upwards force equal to the
value of [Humanoid.JumpPower](Humanoid.md) or the height of
[Humanoid.JumpHeight](Humanoid.md), depending on the value of
[Humanoid.UseJumpPower](Humanoid.md).


**Type:** boolean

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Control

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["AvatarBehavior"]

**Simulationaccess:** true

### Humanoid.JumpHeight

Provides control over the height that the [Humanoid](Humanoid.md) jumps to.


Provides control over the height a [Humanoid](Humanoid.md) jumps, in studs. The
starting value of this property is determined by the value of
[StarterPlayer.CharacterJumpHeight](StarterPlayer.md) which defaults to 7.2.

Although setting this property to 0 will effectively prevent the humanoid
from jumping, it's recommended to disable jumping by disabling the
[HumanoidStateType.Jumping](../enums/HumanoidStateType.md) state through
[Humanoid:SetStateEnabled()](Humanoid.md).

This property is only visible in the
[Properties](../../../studio/properties.md) window if
[Humanoid.UseJumpPower](Humanoid.md) is set to **false**, as it is not relevant
otherwise (instead, [Humanoid.JumpPower](Humanoid.md) is used).


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Jump Settings

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarBehavior"]

**Simulationaccess:** true

### Humanoid.JumpPower

Determines how much upwards force is applied to the [Humanoid](Humanoid.md) when
jumping.


Determines how much upwards force is applied to the [Humanoid](Humanoid.md) when
jumping. The starting value of this property is determined by the value of
[StarterPlayer.CharacterJumpPower](StarterPlayer.md) which defaults to 50 and is
constrained between 0 and 1000. Note that jumps are also influenced by the
[Workspace.Gravity](Workspace.md) property which determines the acceleration due
to gravity.

Although setting this property to 0 will effectively prevent the humanoid
from jumping, it's recommended to disable jumping by disabling the
[HumanoidStateType.Jumping](../enums/HumanoidStateType.md) state through
[Humanoid:SetStateEnabled()](Humanoid.md).

This property is only visible in the
[Properties](../../../studio/properties.md) window if
[Humanoid.UseJumpPower](Humanoid.md) is set to **true**, as it is not relevant
otherwise (instead, [Humanoid.JumpHeight](Humanoid.md) is used).


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Jump Settings

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarBehavior"]

**Simulationaccess:** true

### Humanoid.LeftLeg

A reference to the humanoid's _Left Leg_ part.


A reference to the humanoid's _Left Leg_ part. The value of this property
will always be `nil` if the humanoid's [RigType](Humanoid.md) is
set to R15.


**Type:** BasePart

**Tags:** ["Hidden", "NotReplicated", "Deprecated"]

**Deprecation Message:** This instance only works with the old R6 rig. It will not work with the
R15 rig and should not be used in new work not using the R6 rig.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["AvatarBehavior"]

### Humanoid.MaxHealth

The maximum value of a humanoid's [Health](Humanoid.md).


The maximum value of a humanoid's [Health](Humanoid.md).

The value of this property is used alongside the
[Health](Humanoid.md) property to size the default health bar
display. When a humanoid's [Health](Humanoid.md) reaches
[MaxHealth](Humanoid.md), its health bar may not be displayed,
depending on its [HealthDisplayType](Humanoid.md)
property.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Game

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarBehavior"]

### Humanoid.maxHealth

**Type:** float

**Tags:** ["NotReplicated", "Deprecated"]

**Deprecation Message:** This deprecated property is a variant of `Class.Humanoid.MaxHealth` which
should be used instead.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Game

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["AvatarBehavior"]

### Humanoid.MaxSlopeAngle

The maximum slope angle that a humanoid can walk on without slipping.


This property determines the maximum slope angle that a humanoid can
climb. If the angle of a slope is greater than a humanoid's MaxSlopeAngle,
they will slide down the slope.

When a character spawns, this property is set according to the value of
[StarterPlayer.CharacterMaxSlopeAngle](StarterPlayer.md).

The value of this property is constrained to values between 0° and 89°. It
defaults to 89°, so humanoids can climb pretty much any slope they want by
default.


**Code Samples:** ["limiting-the-slope-a-humanoid-can-walk-up"]

**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Game

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarBehavior"]

### Humanoid.MoveDirection

Describes the direction that the [Humanoid](Humanoid.md) is walking in.


**MoveDirection** is a read-only property that describes the direction a
[Humanoid](Humanoid.md) is walking in, as a unit vector or zero length vector.
The direction is described in world space.

Because this property is read-only, it cannot be set by a [Script](Script.md)
or [LocalScript](LocalScript.md).


**Code Samples:** ["Walking-Camera-Bobble-Effect"]

**Type:** Vector3

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Control

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["AvatarBehavior"]

**Simulationaccess:** true

### Humanoid.NameDisplayDistance

Used in conjunction with the [Humanoid.DisplayDistanceType](Humanoid.md) property
to control the distance from which a humanoid's name can be seen.


The **NameDisplayDistance** property is a number used in conjunction with
the [Humanoid.DisplayDistanceType](Humanoid.md) property to control the distance
from which a humanoid's name can be seen.

See
[Character Name/Health Display](../../../characters/name-health-display.md)
for an in-depth guide on controlling the appearance of character names and
health bars.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

### Humanoid.NameOcclusion

Controls whether a humanoid's name and health bar can be seen behind walls
or other objects.


Controls whether a humanoid's name and health bar can be seen behind walls
or other objects. This property is a [NameOcclusion](../enums/NameOcclusion.md) value and can be
configured to occlude all names, enemy names, or disable occlusion
entirely.

In cases where the [LocalPlayer](Players.md) has no
[Humanoid](Humanoid.md) associated with it, this property instead applies to the
subject [Humanoid](Humanoid.md).

See
[Character Name/Health Display](../../../characters/name-health-display.md)
for an in-depth guide on controlling the appearance of character names and
health bars.


**Code Samples:** ["occlude-player-names"]

**Type:** NameOcclusion

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

### Humanoid.PlatformStand

Determines whether the [Humanoid](Humanoid.md) is currently in the
[HumanoidStateType.PlatformStanding](../enums/HumanoidStateType.md) state.


Determines whether the [Humanoid](Humanoid.md) is currently in the
[HumanoidStateType.PlatformStanding](../enums/HumanoidStateType.md) state. When true, the Humanoid
is in a state where it is free-falling and cannot move. This state behaves
similar to sitting, except that jumping does not free the humanoid from
the state.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Control

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["AvatarBehavior"]

### Humanoid.RequiresNeck

Allows developers to disable the behavior where a player
`Character|character` dies if the Neck [Motor6D](Motor6D.md) is removed or
disconnected even momentarily.


Allows developers to disable the behavior where a player
`Character|character` dies if the Neck [Motor6D](Motor6D.md) is removed or
disconnected even momentarily. This property defaults to true.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarBehavior"]

### Humanoid.RightLeg

A reference to the humanoid's _Right Leg_ part.


A reference to the humanoid's _Right Leg_ part. The value of this property
will always be `nil` if the humanoid's [RigType](Humanoid.md) is
set to R15.


**Type:** BasePart

**Tags:** ["Hidden", "NotReplicated", "Deprecated"]

**Deprecation Message:** This instance only works with the old R6 rig. It will not work with the
R15 rig and should not be used in new work not using the R6 rig.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["AvatarBehavior"]

### Humanoid.RigType

Describes whether this [Humanoid](Humanoid.md) is utilizing the legacy R6
character rig, or the new R15 character rig.


**RigType** describes whether a [Humanoid](Humanoid.md) is utilizing the legacy
R6 character rig, or the newer R15 character rig.

The R6 rig uses 6 visible [Parts](Part.md) while the R15 rig uses 15
visible [Parts](Part.md). R15 rigs have more joints than R6 rigs, making
them much more versatile when being animated.

Note that if this property is set incorrectly, the [Humanoid](Humanoid.md) will
not function correctly. For example, if a R15 humanoid's **RigType** is
set to R6, the [Humanoid](Humanoid.md) will die as there is no [BasePart](BasePart.md)
called **Torso** connected to a [BasePart](BasePart.md) called **Head**.


**Type:** HumanoidRigType

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

### Humanoid.RootPart

A reference to the humanoid's `HumanoidRootPart` object.


A reference to the humanoid's `HumanoidRootPart` object. The
`HumanoidRootPart` is required for all assemblies that include a
[Humanoid](Humanoid.md) and is the primary driving part of the [Humanoid](Humanoid.md)
that controls a humanoid's movement through the 3D world. This part is
normally invisible and typically resides in the local origin center of the
character model.

The `HumanoidRootPart` is included in all platform-wide avatar characters,
and automatically created when a character model is imported into Studio.
It's possible to manually add a `HumanoidRootPart` to a model by adding a
[Part](Part.md) named `HumanoidRootPart` and ensuring it's the root part of
the assembly.

Use this property to reference the specific `HumanoidRootPart` without
searching the model hierarchy. You can get or set the `CFrame` of
this part to change position or reorient the entire character model.

For R15 or higher-fidelity characters, the [Model.PrimaryPart](Model.md) of
the [Player.Character](Player.md) model is also set to `HumanoidRootPart`.

While R6 characters also include a `HumanoidRootPart`, the R6 characters,
[Model.PrimaryPart](Model.md) is set to the `Head` part.


**Type:** BasePart

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": true}

**Capabilities:** ["AvatarBehavior"]

**Simulationaccess:** true

### Humanoid.SeatPart

A reference to the seat that a [Humanoid](Humanoid.md) is currently sitting in,
if any.


SeatPart is a reference to the seat that a [Humanoid](Humanoid.md) is currently
sitting in, if any. The value of this property can be either a
[Seat](Seat.md), or a [VehicleSeat](VehicleSeat.md). It will be _nil_ if the Humanoid
is not currently sitting in a seat.

Note:

- For a bool describing if the [Humanoid](Humanoid.md) is currently sitting or
  not, see [Humanoid.Sit](Humanoid.md)


**Type:** BasePart

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Control

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["AvatarBehavior"]

**Simulationaccess:** true

### Humanoid.Sit

Describes whether the [Humanoid](Humanoid.md) is currently sitting.


The Sit property is a boolean that indicates whether the [Humanoid](Humanoid.md)
is currently sitting. [Humanoids](Humanoid.md) can be forced into a
sitting state by setting this property's value to true. If the
[Humanoid](Humanoid.md) isn't attached to a seat while in its sitting state, it
will trip over with no collision in its legs. A [Humanoid](Humanoid.md) can
escape from the sitting state by jumping.

Note:

- The [Seat](Seat.md) or [VehicleSeat](VehicleSeat.md) the [Humanoid](Humanoid.md) is sitting
  on can be obtained using the [Humanoid.SeatPart](Humanoid.md) property
- It is possible to detect when a Humanoid sits by connecting to the
  [Humanoid.Seated](Humanoid.md) event.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Control

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["AvatarBehavior"]

**Simulationaccess:** true

### Humanoid.TargetPoint

Describes the 3D position where the [Player](Player.md) controlling the
[Humanoid](Humanoid.md) last clicked in the world while using a [Tool](Tool.md).


**Do not use** This property only works with Experimental Mode enabled,
which has been entirely discontinued.

This property describes a 3D position in space where the [Player](Player.md)
controlling this [Humanoid](Humanoid.md) last clicked with a [Tool](Tool.md)
equipped.

This property is primarily used by classic tools to determine what a
humanoid is targeting when they activate a tool. If you give an NPC a
classic rocket launcher, set their **TargetPoint**, and then call the
tool's [Tool:Activate()](Tool.md) function, you can make the NPC fire a
rocket at the target point.


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Control

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["AvatarBehavior"]

### Humanoid.Torso

A reference to a humanoid's root driving part.


A reference to a humanoid's root driving part. Contrary to the name of
this property, it will only point to the Torso part if a humanoid doesn't
have a HumanoidRootPart.


**Type:** BasePart

**Tags:** ["Hidden", "NotReplicated", "Deprecated"]

**Deprecation Message:** This instance only works with the old R6 rig. It will not work with the
R15 rig and should not be used in new work not using the R6 rig.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["AvatarBehavior"]

### Humanoid.UseJumpPower

Determines whether the [JumpHeight](Humanoid.md) (false) or
[Humanoid.JumpPower](Humanoid.md) (true) property is used.


When a character spawns, this property is set according to the value of
[StarterPlayer.CharacterUseJumpPower](StarterPlayer.md), which defaults to true.

When jumping, with this set to false, the [Humanoid.JumpHeight](Humanoid.md)
value is used to ensure the humanoid jumps to that height. With this set
to true, the [Humanoid.JumpPower](Humanoid.md) value is used to apply an upward
force.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Jump Settings

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarBehavior"]

**Simulationaccess:** true

### Humanoid.WalkSpeed

Describes the humanoid's maximum movement speed in studs per second.


This property describes how quickly the [Humanoid](Humanoid.md) is able to walk,
in studs per second. It defaults to the value of
[StarterPlayer.CharacterWalkSpeed](StarterPlayer.md) (`16`), meaning a player
character can move 16 studs in any direction each second.

#### Notes

- When controlled on a mobile device or a gamepad, a humanoid can walk
  slower than its [WalkSpeed](Humanoid.md) if the controlling
  thumbstick is moved just a gradual degree from center.
- You can freeze a humanoid in place by setting
  [WalkSpeed](Humanoid.md) to `0`, effectively preventing the
  controlling player from moving it through the default movement
  mechanisms. Note, however, that [WalkSpeed](Humanoid.md) is
  a client‑replicated property which can be modified locally, so it should
  **not** be used as a security mechanism or as the sole method for
  preventing humanoid movement.
- The default animation script scales a humanoid's movement animations
  based on how fast it is moving relative to the default speed of 16
  studs/second.
- The speed at which the [Humanoid](Humanoid.md) is currently walking can be
  obtained using the [Running](Humanoid.md) event.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Game

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarBehavior"]

**Simulationaccess:** true

### Humanoid.WalkToPart

A reference to a part whose position is trying to be reached by a
humanoid.


`WalkToPart` is a reference to a [BasePart](BasePart.md) that the humanoid is
trying to reach, after having been prompted to do so via the
[MoveTo()](Humanoid.md) method.

When `WalkToPart` is set and a humanoid is actively trying to reach the
part, it will keep updating its [Vector3](../datatypes/Vector3.md) goal to be the position
of the part, plus the [WalkToPoint](Humanoid.md) translated
in object space relative to the rotation of the part. This can be
described in Luau as:

```lua
goal = humanoid.WalkToPart.CFrame:PointToObjectSpace(humanoid.WalkToPoint)
```

Note that simply setting the value of `WalkToPart` is not sufficient to
make a humanoid start "following" a part. Call
[MoveTo()](Humanoid.md) to initiate movement.


**Type:** BasePart

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Control

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["AvatarBehavior"]

### Humanoid.WalkToPoint

The position that a humanoid is trying to reach, after a call to
[Humanoid:MoveTo()](Humanoid.md) is made.


`WalkToPoint` describes the 3D position in space that a humanoid is trying
to reach, after having been prompted to do so via the
[MoveTo()](Humanoid.md) method.

If a humanoid's [WalkToPart](Humanoid.md) is set, the goal is
set by transforming `WalkToPoint` relative to the part's position and
rotation. Otherwise, the humanoid will try to reach the 3D position
specified by `WalkToPoint` directly.

Note that simply setting the value of `WalkToPoint` is not sufficient to
make a humanoid start moving toward a point. Call
[MoveTo()](Humanoid.md) to initiate movement.


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Control

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["AvatarBehavior"]

**Simulationaccess:** true

## Methods

### Humanoid:AddAccessory

Attaches the specified [Accessory](Accessory.md) to the humanoid's parent.


This method attaches the specified [Accessory](Accessory.md) to the humanoid's
parent.

When this method is called, an [Accessory](Accessory.md) is attached to the
character by searching for an [Attachment](Attachment.md) in the humanoid's parent
that shares the same name as an [Attachment](Attachment.md) in the accessory's
**Handle** [Part](Part.md). If one is found, the **Handle** part will be
connected to the parent of the [Attachment](Attachment.md) using a [Weld](Weld.md),
and the weld will be configured so the [Attachments](Attachment.md)
occupy the same space.

If the required [Attachment](Attachment.md) can not be found, then the
[Accessory](Accessory.md) will remain parented to the humanoid's parent but it
will be unattached.

Typically, accessory welds are created on the server, but they can be
created on the client under certain circumstances. In these situations,
client-sided calls to [AddAccessory()](Humanoid.md) may
not always produce the desired behavior and you can use
[BuildRigFromAttachments()](Humanoid.md) to
force the expected weld creation.


**Code Samples:** ["Humanoid-AddAccessory-Example"]

**Parameters**

- accessory (`Instance`): The [Accessory](Accessory.md) to be attached.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["AvatarAppearance"]

### Humanoid:AddCustomStatus

Adds a custom status to the Humanoid.


Adds a BoolValue to the Humanoid's _Status_ object, whose name is equal to
the string passed as the _status_ argument. If the status already exists,
a new BoolValue will not be created.


**Parameters**

- status (`string`): The custom status name to add to the Humanoid.


**Returns**

- result (`boolean`): Whether the custom status was successfully added; returns false if it
already exists.


**Tags:** ["Deprecated"]

**Deprecation Message:** This item is deprecated, as it was a part of the unfinished RbxStatus
library which would have allowed you to add conditions to a Humanoid. Do
not use it for new work.


**Security:** None

**Thread Safety:** Unsafe

### Humanoid:AddStatus

Adds a BoolValue to the Humanoid's _Status_ object.


Adds a BoolValue to the Humanoid's _Status_ object, whose name is equal to
the name of the _Status_ enum passed as the _status_ argument. If the
status already exists, a new BoolValue will not be created.


**Parameters**

- status (`Status`): The [Status](../enums/Status.md) value to add to the Humanoid.


**Returns**

- result (`boolean`): Whether the status was successfully added; returns false if it already
exists.


**Tags:** ["Deprecated"]

**Deprecation Message:** This item is deprecated, as it was a part of the unfinished RbxStatus
library which would have allowed you to add conditions to a Humanoid. Do
not use it for new work.


**Security:** None

**Thread Safety:** Unsafe

### Humanoid:ApplyDescription

Makes the character's look match that of the passed in
[HumanoidDescription](HumanoidDescription.md).


This yielding method makes the character's look match that of the passed
in [HumanoidDescription](HumanoidDescription.md). A copy of the passed
[HumanoidDescription](HumanoidDescription.md) is cached as the [HumanoidDescription](HumanoidDescription.md)
for the [Humanoid](Humanoid.md).

This method is optimized through making the assumption that only this
method is used to change the appearance of the character, and no changes
are made through other means between calls. If changes are made to the
character between calls, then this method may not make the character
reflect the passed in [HumanoidDescription](HumanoidDescription.md) accurately.

This method has been superseded by
[ApplyDescriptionAsync()](Humanoid.md), which
should be used for all new work.


**Parameters**

- humanoidDescription (`HumanoidDescription`): The [HumanoidDescription](HumanoidDescription.md) instance which you want to set the
character to match.


- assetTypeVerification (`AssetTypeVerification`): The asset type verification mode.


**Returns**

- result (`()`): 

**Tags:** ["Yields", "Deprecated"]

**Deprecation Message:** This method has been superseded by
`Class.Humanoid:ApplyDescriptionAsync()|ApplyDescriptionAsync()`.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["AvatarAppearance"]

### Humanoid:ApplyDescriptionAsync

Makes the character's look match that of the passed in
[HumanoidDescription](HumanoidDescription.md). If `HumanoidDescription.UseAvatarSettings` is
true, the Avatar Settings for the experience will also be applied to the
character.


This yielding method makes the character's look match that of the passed
in [HumanoidDescription](HumanoidDescription.md). A copy of the passed
[HumanoidDescription](HumanoidDescription.md) is cached as the [HumanoidDescription](HumanoidDescription.md)
for the [Humanoid](Humanoid.md).

This method is optimized through making the assumption that only this
method is used to change the appearance of the character, and no changes
are made through other means between calls. If changes are made to the
character between calls, then this method may not make the character
reflect the passed in [HumanoidDescription](HumanoidDescription.md) accurately. If you want
to use this method in conjunction with other means of updating the
character, [Humanoid:ApplyDescriptionResetAsync()](Humanoid.md) will always
ensure the character reflects the passed in [HumanoidDescription](HumanoidDescription.md).

#### See Also

- [Humanoid:GetAppliedDescription()](Humanoid.md) which returns the
  [HumanoidDescription](HumanoidDescription.md) currently applied to the humanoid.
- [Players:GetHumanoidDescriptionFromUserIdAsync()](Players.md) which returns a
  [HumanoidDescription](HumanoidDescription.md) describing the avatar for the passed in
  user.
- [Players:GetHumanoidDescriptionFromOutfitIdAsync()](Players.md) which returns
  a [HumanoidDescription](HumanoidDescription.md) whose parameters are initialized to match
  that of the passed in server-side outfit asset.
- [Player:LoadCharacterWithHumanoidDescriptionAsync()](Player.md) which spawns
  a player with the look from the passed in [HumanoidDescription](HumanoidDescription.md).


**Parameters**

- humanoidDescription (`HumanoidDescription`): The [HumanoidDescription](HumanoidDescription.md) instance which you want to set the
character to match.


- assetTypeVerification (`AssetTypeVerification`): The asset type verification mode.


**Returns**

- result (`()`): 

**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["AvatarAppearance"]

### Humanoid:ApplyDescriptionReset

Makes the character's look match that of the passed in
[HumanoidDescription](HumanoidDescription.md), even after external changes.


This yielding method makes the character's look match that of the passed
in [HumanoidDescription](HumanoidDescription.md), even after external changes. A copy of the
passed [HumanoidDescription](HumanoidDescription.md) is cached as the
[HumanoidDescription](HumanoidDescription.md) for the [Humanoid](Humanoid.md).

This method will always ensure the character reflects the passed in
[HumanoidDescription](HumanoidDescription.md), even if changes have been made to the
character not using the [HumanoidDescription](HumanoidDescription.md) system. This is in
contrast to [Humanoid:ApplyDescription()](Humanoid.md) which is optimized and may
incorrectly apply a [HumanoidDescription](HumanoidDescription.md) if the character has been
changed by means other than through the [HumanoidDescription](HumanoidDescription.md)
system.

This method has been superseded by
[ApplyDescriptionResetAsync()](Humanoid.md),
which should be used for all new work.


**Parameters**

- humanoidDescription (`HumanoidDescription`): The [HumanoidDescription](HumanoidDescription.md) instance which you want to set the
character to match.


- assetTypeVerification (`AssetTypeVerification`): The asset type verification mode.


**Returns**

- result (`()`): 

**Tags:** ["Yields", "Deprecated"]

**Deprecation Message:** This method has been superseded by
`Class.Humanoid:ApplyDescriptionResetAsync()|ApplyDescriptionResetAsync()`.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["AvatarAppearance"]

### Humanoid:ApplyDescriptionResetAsync

Makes the character's look match that of the passed in
[HumanoidDescription](HumanoidDescription.md), even after external changes.


This yielding method makes the character's look match that of the passed
in [HumanoidDescription](HumanoidDescription.md), even after external changes. A copy of the
passed [HumanoidDescription](HumanoidDescription.md) is cached as the
[HumanoidDescription](HumanoidDescription.md) for the [Humanoid](Humanoid.md).

This method will always ensure the character reflects the passed in
[HumanoidDescription](HumanoidDescription.md), even if changes have been made to the
character not using the [HumanoidDescription](HumanoidDescription.md) system (for example
not using
[ApplyDescriptionResetAsync()](Humanoid.md)
or [ApplyDescriptionAsync()](https://create.roblox.com/docs/reference/engine/classes/Humanoid.md%29). This
is in contrast to
[ApplyDescriptionAsync()](Humanoid.md) which is
optimized and may incorrectly apply a [HumanoidDescription](HumanoidDescription.md) if the
character has been changed by means other than through the
[HumanoidDescription](HumanoidDescription.md) system.


**Parameters**

- humanoidDescription (`HumanoidDescription`): The [HumanoidDescription](HumanoidDescription.md) instance which you want to set the
character to match.


- assetTypeVerification (`AssetTypeVerification`): The asset type verification mode.


**Returns**

- result (`()`): 

**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["AvatarAppearance"]

### Humanoid:BuildRigFromAttachments

Assembles a tree of [Motor6D](Motor6D.md) joints by attaching together
[Attachment](Attachment.md) objects in a humanoid's character.


This method assembles a tree of [Motor6D](Motor6D.md) joints for the
[Humanoid](Humanoid.md). [Motor6D](Motor6D.md) joints are required for the playback of
[Animations](Animation.md).

Starting from the humanoid's [RootPart](Humanoid.md), this
method collects all [Attachments](Attachment.md) parented in the current
part whose name ends with **RigAttachment**. It then searches for a
matching attachment in the character that shares the same name as the
attachment. Using those two attachments, a [Motor6D](Motor6D.md) joint is
generated based on the parts associated with the two attachments and the
[CFrame](Attachment.md) of the attachments.

[Humanoid:BuildRigFromAttachments()](Humanoid.md) also scales the character and
sets body colors.


**Code Samples:** ["Humanoid-BuildRigFromAttachments-Port", "R15-Package-Importer"]

**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["AvatarBehavior"]

### Humanoid:ChangeState

Sets the [Humanoid](Humanoid.md) to enter the given [HumanoidStateType](../enums/HumanoidStateType.md).


This method causes the [Humanoid](Humanoid.md) to enter the given
[HumanoidStateType](../enums/HumanoidStateType.md), describing the activity the [Humanoid](Humanoid.md) is
currently doing.

Please review the [HumanoidStateType](../enums/HumanoidStateType.md) page for more information on
the particular states, as some have unintuitive names. For example,
[HumanoidStateType.Running](../enums/HumanoidStateType.md) describes a state where the humanoid's
legs are on the ground, including when stationary.

Due to the default behavior of the [Humanoid](Humanoid.md), some states will
automatically be changed when set. For example:

- Setting the state to [HumanoidStateType.Swimming](../enums/HumanoidStateType.md) when the humanoid
  is not in the water will cause it to be automatically set to
  [HumanoidStateType.GettingUp](../enums/HumanoidStateType.md).
- As it is unused, setting the state to
  [HumanoidStateType.PlatformStanding](../enums/HumanoidStateType.md) will cause the humanoid state
  to be automatically set to [HumanoidStateType.Running](../enums/HumanoidStateType.md).

Note that in order to set the [Humanoid](Humanoid.md) state using this method,
you must do so from a [LocalScript](LocalScript.md) and the client must have
[network ownership](../../../physics/network-ownership.md) of the
[Player.Character](Player.md). Alternatively, you can call this method from a
server-side [Script](Script.md), but the server must have network ownership of
the player character.

See also [Humanoid:SetStateEnabled()](Humanoid.md) to enable or disable a
particular state, and [Humanoid:GetState()](Humanoid.md) to get the current
humanoid state.


**Code Samples:** ["double-jump"]

**Parameters**

- state (`HumanoidStateType`): The [HumanoidStateType](../enums/HumanoidStateType.md) that the [Humanoid](Humanoid.md) is to perform.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["AvatarBehavior"]

**Simulationaccess:** true

### Humanoid:EquipTool

Makes the [Humanoid](Humanoid.md) equip the given [Tool](Tool.md).


This method makes the [Humanoid](Humanoid.md) equip the given [Tool](Tool.md).

When this method is called, the [Humanoid](Humanoid.md) will first automatically
unequip all [Tools](Tool.md) that it currently has equipped.

Although they will be equipped, [Tools](Tool.md) for which
[Tool.RequiresHandle](Tool.md) is `true` will not function if they have no
handle, regardless if this method is used to equip them or not.

See also [Humanoid:UnequipTools()](Humanoid.md).


**Parameters**

- tool (`Instance`): The [Tool](Tool.md) to equip.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["AvatarBehavior"]

### Humanoid:GetAccessories

Returns an array of [Accessory](Accessory.md) objects that the humanoid's parent
is currently wearing.


This method returns an array of [Accessory](Accessory.md) objects that the
humanoid's parent is currently wearing. All such [Accessory](Accessory.md) objects
will be included, regardless of whether they're attached or not.

If the [Humanoid](Humanoid.md) has no [Accessory](Accessory.md) objects, an empty array
will be returned.

See also [Humanoid:AddAccessory()](Humanoid.md) to attach an [Accessory](Accessory.md) to
a humanoid's parent.


**Code Samples:** ["remove-accessories-after-loading"]

**Returns**

- result (`Array`): An array of [Accessory](Accessory.md) objects that are parented to the
humanoid's parent.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["AvatarAppearance"]

### Humanoid:GetAppliedDescription

Returns a copy of the humanoid's cached [HumanoidDescription](HumanoidDescription.md) which
describes its current look.


This method returns a copy of the humanoid's cached
[HumanoidDescription](HumanoidDescription.md) which describes its current look. This can be
used to quickly determine a character's look and to assign their look to
other characters using the [Humanoid:ApplyDescriptionAsync()](Humanoid.md)
method.

#### See Also

- [Players:GetHumanoidDescriptionFromUserIdAsync()](Players.md) which returns a
  [HumanoidDescription](HumanoidDescription.md) describing the avatar for the passed in
  user.
- [Players:GetHumanoidDescriptionFromOutfitIdAsync()](Players.md) which returns
  a [HumanoidDescription](HumanoidDescription.md) whose parameters are initialized to match
  that of the passed in server-side outfit asset.
- [Player:LoadCharacterWithHumanoidDescriptionAsync()](Player.md) which spawns
  a player with the look from the passed in [HumanoidDescription](HumanoidDescription.md).


**Returns**

- result (`HumanoidDescription`): A copy of the [HumanoidDescription](HumanoidDescription.md) currently applied to the
humanoid.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["AvatarAppearance"]

### Humanoid:GetBodyPartR15

Pass a body part to this method (the body part should be a sibling of
Humanoid, and a child of a Model) to get the [BodyPartR15](../enums/BodyPartR15.md) of the
[Part](Part.md).


This method returns what [BodyPartR15](../enums/BodyPartR15.md) a [Part](Part.md) is, or
[BodyPartR15.Unknown](../enums/BodyPartR15.md) if the part is not an R15 body part. This
method allows developers to retrieve player body parts independent of what
the actual body part names are, instead returning an enum.

It can be used in conjunction with [Humanoid:ReplaceBodyPartR15()](Humanoid.md).
For example, if a player's body part touches something, this function will
return get a part instance. Developers can then look up what part of the
body that was, like head or arm. Then depending on what that part was,
developers can either perform some gameplay action or replace that part
with some other part - perhaps showing damage.

This method can be useful for games where hit location is important. For
example, it can be used to determine if a player is hit in the leg and
then slow them down based on the injury.


**Parameters**

- part (`Instance`): The specified part being checked to see if it is an R15 body part.


**Returns**

- result (`BodyPartR15`): The specified part's R15 body part type or unknown if the part is not
a body part.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["AvatarBehavior"]

### Humanoid:GetLimb

Returns the [Limb](../enums/Limb.md) enum that is associated with the given
[Part](Part.md).


This method returns the [Limb](../enums/Limb.md) enum that is associated with the given
[Part](Part.md). It works for both R15 and R6 rigs, for example:

```lua
-- For R15
print(humanoid:GetLimb(character.LeftUpperLeg))  -- Enum.Limb.LeftLeg
print(humanoid:GetLimb(character.LeftLowerLeg))  -- Enum.Limb.LeftLeg
print(humanoid:GetLimb(character.LeftFoot))  -- Enum.Limb.LeftLeg

-- For R6
print(humanoid:GetLimb(character:FindFirstChild("Left Leg")))  -- Enum.Limb.LeftLeg
```

Note that [Humanoid:GetLimb()](Humanoid.md) will throw an error if the part's
parent is not set to the humanoid's parent.


**Code Samples:** ["Humanoid-GetLimb1"]

**Parameters**

- part (`Instance`): The [Part](Part.md) for which the [Enum.Limb](../enums/Limb.md) is to be
retrieved.


**Returns**

- result (`Limb`): The [Limb](../enums/Limb.md) the part corresponds with.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["AvatarBehavior"]

### Humanoid:GetMoveVelocity

Returns the current intended movement velocity of the Humanoid.


Returns the Humanoid's intended movement velocity as a [Vector3](../datatypes/Vector3.md).
The result is the product of [WalkSpeed](Humanoid.md), the
intended movement direction, and the current percent walk speed. If the
Humanoid is not moving, this returns `(0, 0, 0)`.


**Returns**

- result (`Vector3`): A [Vector3](../datatypes/Vector3.md) representing the Humanoid's intended movement
velocity in world space.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["AvatarBehavior"]

### Humanoid:GetPlayingAnimationTracks

Returns an array of all [AnimationTracks](AnimationTrack.md) that are
currently being played on the [Humanoid](Humanoid.md).


This method returns an array of all [AnimationTracks](AnimationTrack.md)
that are currently being played on the [Humanoid](Humanoid.md). A typical use for
this method is stopping currently playing tracks using
[AnimationTrack:Stop()](AnimationTrack.md).

Beware that this method will not return
[AnimationTracks](AnimationTrack.md) that have loaded but are **not
playing**. If you want to track these you will need to index them
manually.


**Returns**

- result (`Array`): An array of currently playing [AnimationTracks](AnimationTrack.md).


**Tags:** ["Deprecated"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Animation"]

### Humanoid:GetRelativeVelocityAtFloor

Returns the humanoid's actual physical velocity relative to the surface it
is standing on as a [Vector3](../datatypes/Vector3.md) in world-space orientation.


Returns the humanoid's actual physical velocity relative to the surface it
is standing on as a [Vector3](../datatypes/Vector3.md) in world-space orientation. This
accounts for moving platforms by subtracting floor velocity from the
humanoid's body velocity. Unlike [Humanoid:GetMoveVelocity()](Humanoid.md), which
returns the intended input-driven velocity, this reflects the humanoid's
true physics-based motion — useful for animation speed scaling or
detecting whether a character is actually moving versus pushing against a
wall. When the humanoid is airborne, the floor velocity component uses the
last cached value from when it was grounded.


**Returns**

- result (`Vector3`): The humanoid's velocity relative to the floor surface, as a
[Vector3](../datatypes/Vector3.md) in world-space orientation. Returns `(0, 0, 0)` if
the humanoid has no root part.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["AvatarBehavior"]

**Simulationaccess:** true

### Humanoid:GetState

Returns the humanoid's current [HumanoidStateType](../enums/HumanoidStateType.md).


This method returns the humanoid's current [HumanoidStateType](../enums/HumanoidStateType.md),
describing the activity the [Humanoid](Humanoid.md) is currently doing, such as
jumping or swimming.

See also [Humanoid:SetStateEnabled()](Humanoid.md) to enable or disable a
particular state, and [Humanoid:ChangeState()](Humanoid.md) to change the current
humanoid state.


**Code Samples:** ["double-jump"]

**Returns**

- result (`HumanoidStateType`): The current [HumanoidStateType](../enums/HumanoidStateType.md) of the [Humanoid](Humanoid.md).


**Security:** None

**Thread Safety:** Safe

**Capabilities:** ["AvatarBehavior"]

**Simulationaccess:** true

### Humanoid:GetStateEnabled

Returns whether a [HumanoidStateType](../enums/HumanoidStateType.md) is enabled for the
[Humanoid](Humanoid.md).


The GetStateEnabled method returns whether a [HumanoidStateType](../enums/HumanoidStateType.md) is
enabled for the [Humanoid](Humanoid.md).

The humanoid state describes the activity the humanoid is currently doing.

When a particular [HumanoidStateType](../enums/HumanoidStateType.md) is disabled, the humanoid can
never enter that state. This is true regardless if the attempt to change
state is made using [Humanoid:ChangeState()](Humanoid.md) or Roblox internal
humanoid code.

See also:

- For an event that fires when a humanoid state is enabled or disabled see
  [Humanoid.StateEnabledChanged](Humanoid.md)
- To enable or disable a [Humanoid](Humanoid.md) state use
  [Humanoid:SetStateEnabled()](Humanoid.md)


**Code Samples:** ["setting-and-getting-humanoid-states"]

**Parameters**

- state (`HumanoidStateType`): The given [HumanoidStateType](../enums/HumanoidStateType.md).


**Returns**

- result (`boolean`): Whether the given [HumanoidStateType](../enums/HumanoidStateType.md) is enabled.


**Security:** None

**Thread Safety:** Safe

**Capabilities:** ["AvatarBehavior"]

**Simulationaccess:** true

### Humanoid:GetStatuses

Returns a table of the Humanoid's statuses, and custom statuses.


The GetStatuses method returns a table of the Humanoid's statuses, and
custom statuses.


**Returns**

- result (`Array`): An array of strings representing the names of all statuses currently
applied to the Humanoid.


**Tags:** ["Deprecated"]

**Deprecation Message:** This item is deprecated, as it was a part of the unfinished RbxStatus
library which would have allowed you to add conditions to a Humanoid. Do
not use it for new work.


**Security:** None

**Thread Safety:** Unsafe

### Humanoid:HasCustomStatus

Returns boolean based on if custom statuses exist.


The HasCustomStatus method returns boolean based on if custom statuses
exist.


**Parameters**

- status (`string`): The custom status name to check for.


**Returns**

- result (`boolean`): Whether the specified custom status exists on the Humanoid.


**Tags:** ["Deprecated"]

**Deprecation Message:** This item is deprecated, as it was a part of the unfinished RbxStatus
library which would have allowed you to add conditions to a Humanoid. Do
not use it for new work.


**Security:** None

**Thread Safety:** Unsafe

### Humanoid:HasStatus

Returns a boolean based on if a status exists.


The HasStatus method returns a boolean based on if a status exists.


**Parameters**

- status (`Status`): The [Status](../enums/Status.md) value to check for.


**Returns**

- result (`boolean`): Whether the specified status exists on the Humanoid.


**Tags:** ["Deprecated"]

**Deprecation Message:** This item is deprecated, as it was a part of the unfinished RbxStatus
library which would have allowed you to add conditions to a Humanoid. Do
not use it for new work.


**Security:** None

**Thread Safety:** Unsafe

### Humanoid:LoadAnimation

Loads an [Animation](Animation.md) onto a [Humanoid](Humanoid.md), returning an
[AnimationTrack](AnimationTrack.md) that can be used for playback.


This method loads an [Animation](Animation.md) onto a [Humanoid](Humanoid.md), returning
an [AnimationTrack](AnimationTrack.md) that can be used for playback.


**Parameters**

- animation (`Animation`): The [Animation](Animation.md) to load.


**Returns**

- result (`AnimationTrack`): The [AnimationTrack](AnimationTrack.md) created from the loaded [Animation](Animation.md).


**Tags:** ["Deprecated"]

**Deprecation Message:** This function is deprecated in favor of using
`Class.Animator:LoadAnimation()` directly (the `Class.Animator` may be
created while editing or at runtime).


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Animation"]

**Simulationaccess:** true

### Humanoid:loadAnimation

**Parameters**

- animation (`Animation`): 

**Returns**

- result (`AnimationTrack`): 

**Tags:** ["Deprecated"]

**Deprecation Message:** This deprecated method is a variant of `Class.Humanoid:LoadAnimation()`.
`Class.Animator:LoadAnimation()` should be used instead.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Animation"]

**Simulationaccess:** true

### Humanoid:Move

Causes the [Humanoid](Humanoid.md) to walk in the given direction.


This method causes the [Humanoid](Humanoid.md) to walk in the given
[Vector3](../datatypes/Vector3.md) direction.

By default, the direction is in world terms, but if the `relativeToCamera`
parameter is `true`, the direction is relative to the [CFrame](../datatypes/CFrame.md) of
the [CurrentCamera](Workspace.md). As the negative **Z**
direction is considered "forwards" in Roblox, the following code will make
the humanoid walk in the direction of the
[CurrentCamera](Workspace.md).

```lua
humanoid:Move(Vector3.new(0, 0, -1), true)
```

When this method is called, the [Humanoid](Humanoid.md) will move until the
method is called again. However, this method will be overwritten in the
next frame by Roblox's default character control script. This can be
avoided by either calling this function every frame using
[RunService:BindToRenderStep()](RunService.md) (see example), or overwriting the
control scripts in [StarterPlayerScripts](StarterPlayerScripts.md).

This method can be called on the server, but this should only be done when
the server has [network ownership](../../../physics/network-ownership.md)
of the humanoid's assembly.

See also [Humanoid:MoveTo()](Humanoid.md) which makes a[Humanoid](Humanoid.md) walk to a
point, and [Player:Move()](Player.md) which effectively calls this function.


**Code Samples:** ["moving-a-humanoid-forwards"]

**Parameters**

- moveDirection (`Vector3`): The direction to walk in.


- relativeToCamera (`boolean`): Set to `true` if the `moveDirection` parameter should be taken as
relative to the [CurrentCamera](Workspace.md).


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["AvatarBehavior"]

**Simulationaccess:** true

### Humanoid:MoveTo

Causes the [Humanoid](Humanoid.md) to attempt to walk to the given location by
setting the [Humanoid.WalkToPoint](Humanoid.md) and [Humanoid.WalkToPart](Humanoid.md)
properties.


This method causes the [Humanoid](Humanoid.md) to attempt to walk to a given
location by setting the [WalkToPoint](Humanoid.md) and
[WalkToPart](Humanoid.md) properties, corresponding to the
`location` and `part` parameters.

If the `part` parameter is specified, the [Humanoid](Humanoid.md) will still
attempt to walk to the `location` parameter's point. However, if the
`part` moves, the point will move to be at the same position **relative to
the part**.

Note that the movement operation will time out after 8 seconds if the
humanoid doesn't reach its goal (this timeout exists so that humanoids do
not get stuck waiting for [MoveToFinished](Humanoid.md)
to fire). If you don't want this to happen, call `MoveTo()` at a repeated
interval so that the timeout keeps resetting.

[MoveTo()](Humanoid.md) ends if any of the following conditions
apply:

- The character arrives at its destination, assuming a ~1 stud threshold
  to account for various humanoid speeds and framerates.

- The character gets stuck and the timer expires.

- The value of either [WalkToPoint](Humanoid.md) or
  [WalkToPart](Humanoid.md) changes.

- A script calls [Move()](Humanoid.md) with a new `moveDirection`
  parameter.

- A script changes the [CFrame](BasePart.md) property of the
  humanoid's [RootPart](Humanoid.md).


**Code Samples:** ["humanoid-moveto-without-time-out"]

**Parameters**

- location (`Vector3`): The position to set [Humanoid.WalkToPoint](Humanoid.md) to.


- part (`Instance`): The [BasePart](BasePart.md) to set [Humanoid.WalkToPart](Humanoid.md) to.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["AvatarBehavior"]

**Simulationaccess:** true

### Humanoid:PlayEmote

Plays emotes and returns if was successfully ran.


This yielding method looks up the emote by name in the
[HumanoidDescription](HumanoidDescription.md) currently applied to the [Humanoid](Humanoid.md) and
plays it. If the emote cannot be found in the [HumanoidDescription](HumanoidDescription.md),
the method errors.

This method has been superseded by
[PlayEmoteAsync()](Humanoid.md), which should be used
for all new work.


**Parameters**

- emoteName (`string`): name of the emote to play.


**Returns**

- result (`boolean`): successfully played.


**Tags:** ["Yields", "Deprecated"]

**Deprecation Message:** This method has been superseded by
`Class.Humanoid:PlayEmoteAsync()|PlayEmoteAsync()`.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["AvatarBehavior"]

### Humanoid:PlayEmoteAsync

Plays emotes and returns if was successfully ran.


If the emote could not be played because the emoteName is not found in the
HumanoidDescription, this method will give an error. The method will
return true to indicate that the emote was played successfully.


**Parameters**

- emoteName (`string`): name of the emote to play.


**Returns**

- result (`boolean`): successfully played.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["AvatarBehavior"]

### Humanoid:RemoveAccessories

Removes all [Accessory](Accessory.md) objects worn by the humanoid's parent.


This method removes all [Accessory](Accessory.md) objects worn by the humanoid's
parent. For player [Characters](Player.md), this will remove
all hats and other accessories.

This method removes [Accessory](Accessory.md) object by calling
[Instance:Destroy()](Instance.md) on them, meaning the
[Parent](Instance.md) of the accessories are set to `nil` and
locked.

See also [Humanoid:AddAccessory()](Humanoid.md) to attach an [Accessory](Accessory.md),
and [Humanoid:GetAccessories()](Humanoid.md) to get all [Accessory](Accessory.md) objects
belonging to a [Humanoid](Humanoid.md).


**Code Samples:** ["remove-accessories-after-loading"]

**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["AvatarAppearance"]

### Humanoid:RemoveCustomStatus

Removes the defined custom status from the Status model in the Humanoid..


The RemoveCustomStatus method removes the defined custom status from the
Status model in the Humanoid..


**Parameters**

- status (`string`): The custom status name to remove from the Humanoid.


**Returns**

- result (`boolean`): Whether the custom status was successfully removed; returns false if
it does not exist.


**Tags:** ["Deprecated"]

**Deprecation Message:** This item is deprecated, as it was a part of the unfinished RbxStatus
library which would have allowed you to add conditions to a Humanoid. Do
not use it for new work.


**Security:** None

**Thread Safety:** Unsafe

### Humanoid:RemoveStatus

Removes the defined status from the Status model in the Humanoid.


The RemoveStatus method removes the defined status from the Status model
in the Humanoid.


**Parameters**

- status (`Status`): The [Status](../enums/Status.md) value to remove from the Humanoid.


**Returns**

- result (`boolean`): Whether the status was successfully removed; returns false if it does
not exist.


**Tags:** ["Deprecated"]

**Deprecation Message:** This item is deprecated, as it was a part of the unfinished RbxStatus
library which would have allowed you to add conditions to a Humanoid. Do
not use it for new work.


**Security:** None

**Thread Safety:** Unsafe

### Humanoid:ReplaceBodyPartR15

Dynamically replaces a Humanoid body part with a different part.


Dynamically replaces a R15/Rthro limb part in a Humanoid with a different
part. The part is automatically scaled as normal.

This method is useful for modifying characters during gameplay or building
characters from a base rig. The related method
[GetBodyPartR15](Humanoid.md) can come in handy when
using this method.

The name of the part passed in should match with the name of the
BodyPartR15 Enum passed in.


**Parameters**

- bodyPart (`BodyPartR15`): The body part to replace. [BodyPartR15.Unknown](../enums/BodyPartR15.md) will fail.


- part (`BasePart`): The [Part](Part.md) [Instance](Instance.md) which will be parented to the
character.


**Returns**

- result (`boolean`): Whether the body part replacement was successful; returns false if the
specified body part could not be found in the character.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["AvatarAppearance"]

### Humanoid:SetStateEnabled

Sets whether a given [HumanoidStateType](../enums/HumanoidStateType.md) is enabled for the
[Humanoid](Humanoid.md).


This method sets whether a given [HumanoidStateType](../enums/HumanoidStateType.md) is enabled for
the [Humanoid](Humanoid.md). When a particular [HumanoidStateType](../enums/HumanoidStateType.md) is
disabled, the [Humanoid](Humanoid.md) can never enter that state. This is true
regardless if the attempt to change state is made using
[Humanoid:ChangeState()](Humanoid.md) or Roblox internal [Humanoid](Humanoid.md) code.

Note that using `SetStateEnabled()` on the server does not replicate the
change to the client, nor vice-versa.


**Code Samples:** ["jump-cooldown"]

**Parameters**

- state (`HumanoidStateType`): The [HumanoidStateType](../enums/HumanoidStateType.md) to be enabled or disabled.


- enabled (`boolean`): `true` if `state` is to be enabled, `false` if `state` is to be
disabled.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["AvatarBehavior"]

**Simulationaccess:** true

### Humanoid:TakeDamage

Lowers the [Humanoid.Health](Humanoid.md) of the [Humanoid](Humanoid.md) by the given
_amount_ if it is not protected by a [ForceField](ForceField.md).


This method lowers the [Humanoid.Health](Humanoid.md) of the [Humanoid](Humanoid.md) by
the given _amount_ if it is not protected by a [ForceField](ForceField.md)

This method accepts negative values for the _amount_ parameter. This will
increase the humanoid's [Humanoid.Health](Humanoid.md). However this will only
have an effect if no [ForceField](ForceField.md) is present.

#### How do ForceFields protect against TakeDamage

A [Humanoid](Humanoid.md) is considered protected by a [ForceField](ForceField.md) if a
[ForceField](ForceField.md) meets one of the following criteria:

- The [ForceField](ForceField.md) shares the same [Instance.Parent](Instance.md) as the
  [Humanoid](Humanoid.md)
- The [ForceField](ForceField.md) is parented to the [Humanoid.RootPart](Humanoid.md) of
  the [Humanoid](Humanoid.md)
- The [ForceField](ForceField.md) is parented to an ancestor of the
  [Humanoid](Humanoid.md) other than the [Workspace](Workspace.md)

To do damage to a [Humanoid](Humanoid.md) irrespective of any
[ForceFields](ForceField.md) present, set [Humanoid.Health](Humanoid.md)
directly.

For more information on how [ForceFields](ForceField.md) protect
[Humanoids](Humanoid.md) see the [ForceField](ForceField.md) page.


**Code Samples:** ["Humanoid-TakeDamage1"]

**Parameters**

- amount (`float`): The damage, or amount to be deduced from the [Humanoid.Health](Humanoid.md).


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["AvatarBehavior"]

### Humanoid:takeDamage

**Parameters**

- amount (`float`): 

**Returns**

- result (`()`): 

**Tags:** ["Deprecated"]

**Deprecation Message:** This deprecated method is a variant of `Class.Humanoid:TakeDamage()`,
which should be used instead.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["AvatarBehavior"]

### Humanoid:UnequipTools

Unequips any [Tool](Tool.md) currently equipped by the [Humanoid](Humanoid.md).


This method unequips any [Tool](Tool.md) currently equipped by the
[Humanoid](Humanoid.md). The unequipped [Tool](Tool.md) will be parented to the
[Backpack](Backpack.md) of the [Player](Player.md) associated with the
[Humanoid](Humanoid.md).

If no [Tool](Tool.md) is equipped, this method will do nothing.

Although [Tools](Tool.md) can be equipped by NPCs, this method only
works on [Humanoids](Humanoid.md) with a corresponding [Player](Player.md),
as a [Backpack](Backpack.md) object is required to parent the unequipped
[Tool](Tool.md) to.

See also [Humanoid:EquipTool()](Humanoid.md).


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["AvatarBehavior"]

## Events

### Humanoid.AnimationPlayed

Fires when an [AnimationTrack](AnimationTrack.md) begins playing on the
[Humanoid](Humanoid.md).


The AnimationPlayed event fires when an [AnimationTrack](AnimationTrack.md) begins
playing on the [Humanoid](Humanoid.md).

A common use for this function is to connect the
[AnimationTrack.KeyframeReached](AnimationTrack.md) event for the playing
AnimationTrack, so additional effects can be added to the animation (for
example [Sounds](Sound.md) and
[ParticleEmitters](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter.md%29).

This event can be used for any [Humanoid](Humanoid.md) regardless if it belongs
to the local player's client or not.

See also:

- For the [AnimationController](AnimationController.md) equivalent of this event, please see
  [AnimationController.AnimationPlayed](AnimationController.md)


**Code Samples:** ["pausing-an-animation-when-a-keyframe-is-reached"]

**Parameters**

- animationTrack (`AnimationTrack`): The [AnimationTrack](AnimationTrack.md) that has begun playing.


**Tags:** ["Deprecated"]

**Security:** None

**Capabilities:** ["Animation"]

### Humanoid.ApplyDescriptionFinished

Fires when a [HumanoidDescription](HumanoidDescription.md) has finished being applied to the
[Humanoid](Humanoid.md).


Fires when the [Humanoid](Humanoid.md) finishes applying a
[HumanoidDescription](HumanoidDescription.md) to the character, at the end of
[Humanoid:ApplyDescriptionAsync()](Humanoid.md) or
[Humanoid:ApplyDescriptionResetAsync()](Humanoid.md). The `description` parameter
is the [HumanoidDescription](HumanoidDescription.md) that was applied.

The event fires on the server and replicates to clients, so server or
client listeners can respond when the character's appearance has been
updated.


**Parameters**

- description (`HumanoidDescription`): The [HumanoidDescription](HumanoidDescription.md) that was applied to the character.


**Security:** None

**Capabilities:** ["AvatarAppearance"]

### Humanoid.Climbing

Fires when the speed at which a [Humanoid](Humanoid.md) is climbing changes.


Fires when the speed at which a [Humanoid](Humanoid.md) is climbing changes.

[Humanoids](Humanoid.md) can climb up ladders made out of
[Parts](BasePart.md) or [TrussParts](TrussPart.md).

[Humanoids](Humanoid.md) climb at 70% of their
[Humanoid.WalkSpeed](Humanoid.md).

This event will not always fire with a speed of 0 when the
[Humanoid](Humanoid.md) stops climbing.

See also:

- For swimming and running see the [Humanoid.Swimming](Humanoid.md) and
  [Humanoid.Running](Humanoid.md) events
- You can also detect when a [Humanoid](Humanoid.md) is climbing using the
  [Humanoid.StateChanged](Humanoid.md) event
- You can disable climbing using the [Humanoid:SetStateEnabled()](Humanoid.md)
  function


**Code Samples:** ["Humanoid-Climbing1"]

**Parameters**

- speed (`float`): The speed at which the [Humanoid](Humanoid.md) is currently climbing.


**Security:** None

**Capabilities:** ["AvatarBehavior"]

### Humanoid.CustomStatusAdded

Fired when a status is added to the Humanoid.


The CustomStatusAdded event fires when a status is added to the Humanoid
via the [Humanoid:AddCustomStatus()](Humanoid.md) method.


**Parameters**

- status (`string`): The name of the custom status that was added.


**Tags:** ["Deprecated"]

**Deprecation Message:** This item is deprecated, as it was a part of the unfinished RbxStatus
library which would have allowed you to add conditions to a Humanoid. Do
not use it for new work.


**Security:** None

### Humanoid.CustomStatusRemoved

Fired when a status is removed from the Humanoid.


The CustomStatusRemoved event fires when a status is removed from the
Humanoid via the [Humanoid:RemoveCustomStatus()](Humanoid.md) method.


**Parameters**

- status (`string`): The name of the custom status that was removed.


**Tags:** ["Deprecated"]

**Deprecation Message:** This item is deprecated, as it was a part of the unfinished RbxStatus
library which would have allowed you to add conditions to a Humanoid. Do
not use it for new work.


**Security:** None

### Humanoid.Died

Fires when the [Humanoid](Humanoid.md) dies.


This event fires when the [Humanoid](Humanoid.md) dies, usually when
[Humanoid.Health](Humanoid.md) reaches 0. This could be caused either by
disconnecting their head from their [Humanoid.Torso](Humanoid.md), or directly
setting the health property.

This event only fires if the [Humanoid](Humanoid.md) is a descendant of the
[Workspace](Workspace.md). If the `Dead` [HumanoidStateType](../enums/HumanoidStateType.md) is disabled it
will not fire.


**Code Samples:** ["Humanoid-Died1"]

**Security:** None

**Capabilities:** ["AvatarBehavior"]

### Humanoid.FallingDown

Fires when the [Humanoid](Humanoid.md) enters or leaves the `FallingDown`
[HumanoidStateType](../enums/HumanoidStateType.md).


The FallingDown event fires when the [Humanoid](Humanoid.md) enters and leaves
the `FallingDown` [HumanoidStateType](../enums/HumanoidStateType.md).

The [Humanoid](Humanoid.md) will enter the `GettingUp` state 3 seconds after the
`FallingDown` state is enabled. When this happens this event will fire
with an _active_ value of _false_, and [Humanoid.GettingUp](Humanoid.md) will
fire with an _active_ value of _true_.


**Parameters**

- active (`boolean`): Describes whether the [Humanoid](Humanoid.md) is entering or leaving the
`FallingDown` [HumanoidStateType](../enums/HumanoidStateType.md).


**Security:** None

**Capabilities:** ["AvatarBehavior"]

### Humanoid.FreeFalling

Fires when the [Humanoid](Humanoid.md) enters or leaves the `Freefall`
[HumanoidStateType](../enums/HumanoidStateType.md).


This event fires when the [Humanoid](Humanoid.md) enters or leaves the `Freefall`
[HumanoidStateType](../enums/HumanoidStateType.md).

The _active_ parameter represents whether the [Humanoid](Humanoid.md) is entering
or leaving the `Freefall` state.

Although the `Freefall` state generally ends when the [Humanoid](Humanoid.md)
reaches the ground, this event may fire with _active_ equal to _false_ if
the state is changed while the [Humanoid](Humanoid.md) is falling. For this
reason, you should use [Humanoid.StateChanged](Humanoid.md) and listen for the
`Landed` state to work out when a [Humanoid](Humanoid.md) has landed.


**Parameters**

- active (`boolean`): Whether the [Humanoid](Humanoid.md) is entering or leaving the `Freefall`
[HumanoidStateType](../enums/HumanoidStateType.md).


**Security:** None

**Capabilities:** ["AvatarBehavior"]

### Humanoid.GettingUp

Fires when the [Humanoid](Humanoid.md) enters or leaves the `GettingUp`
[HumanoidStateType](../enums/HumanoidStateType.md).


This event fires when the [Humanoid](Humanoid.md) enters or leaves the
[HumanoidStateType.GettingUp](../enums/HumanoidStateType.md) state, a transition state that is
activated shortly after the [Humanoid](Humanoid.md) enters the
[FallingDown](../enums/HumanoidStateType.md) (3 seconds) or
[Ragdoll](../enums/HumanoidStateType.md) (1 second) states.

When a [Humanoid](Humanoid.md) attempts to get back up, this event will first
fire with an `active` parameter of `true` before shortly after firing
again with an `active` parameter of `false`.

To force a [Humanoid](Humanoid.md) to fall over, use the
[Humanoid:ChangeState()](Humanoid.md) function with
[HumanoidStateType.FallingDown](../enums/HumanoidStateType.md).


**Parameters**

- active (`boolean`): Whether the [Humanoid](Humanoid.md) is entering or leaving the `GettingUp`
[HumanoidStateType](../enums/HumanoidStateType.md).


**Security:** None

**Capabilities:** ["AvatarBehavior"]

### Humanoid.HealthChanged

Fires when the [Humanoid.Health](Humanoid.md) changes (or when the
[Humanoid.MaxHealth](Humanoid.md) is set).


This event fires when the [Humanoid.Health](Humanoid.md) changes. However, it
will not fire if the health is increasing from a value equal to or greater
than the [Humanoid.MaxHealth](Humanoid.md).

When [Humanoid.Health](Humanoid.md) reaches zero, the [Humanoid](Humanoid.md) will die
and the [Humanoid.Died](Humanoid.md) event will fire. This event will fire with a
value of zero.


**Code Samples:** ["Humanoid-HealthChanged1", "Health-Bar"]

**Parameters**

- health (`float`): The new value of [Humanoid.Health](Humanoid.md).


**Security:** None

**Capabilities:** ["AvatarBehavior"]

### Humanoid.Jumping

Fires when the [Humanoid](Humanoid.md) enters and leaves the `Jumping`
[HumanoidStateType](../enums/HumanoidStateType.md).


This event fires when the [Humanoid](Humanoid.md) enters and leaves the `Jumping`
[HumanoidStateType](../enums/HumanoidStateType.md).

When a [Humanoid](Humanoid.md) jumps, this event fires with an `active` parameter
of `true` before shortly afterwards firing again with an `active`
parameter of `false`. This second firing does not correspond with a
[Humanoid](Humanoid.md) landing; for that, listen for the `Landed`
[HumanoidStateType](../enums/HumanoidStateType.md) using [Humanoid.StateChanged](Humanoid.md).

You can disable jumping using the [Humanoid:SetStateEnabled()](Humanoid.md)
function.


**Parameters**

- active (`boolean`): Whether the [Humanoid](Humanoid.md) is entering or leaving the `Jumping`
[HumanoidStateType](../enums/HumanoidStateType.md).


**Security:** None

**Capabilities:** ["AvatarBehavior"]

### Humanoid.MoveToFinished

Fires when the [Humanoid](Humanoid.md) finishes walking to a goal declared by
[Humanoid:MoveTo()](Humanoid.md).


This event fires when the [Humanoid](Humanoid.md) finishes walking to a goal
declared by the [Humanoid.WalkToPoint](Humanoid.md) and
[Humanoid.WalkToPart](Humanoid.md) properties.

The [Humanoid.WalkToPoint](Humanoid.md) and [Humanoid.WalkToPart](Humanoid.md)
properties can be set individually, or using the [Humanoid:MoveTo()](Humanoid.md)
function.

If the [Humanoid](Humanoid.md) reaches its goal within 8 seconds, this event will
return with _reached_ as true. If the goal is not reached within 8 seconds
the [Humanoid](Humanoid.md) will stop walking and _reached_ will be false. This
timeout can be reset be calling [Humanoid:MoveTo()](Humanoid.md) again within the
timeout period.


**Code Samples:** ["humanoid-moveto-without-time-out"]

**Parameters**

- reached (`boolean`): A boolean indicating whether the [Humanoid](Humanoid.md) reached is goal.
_True_ if the [Humanoid](Humanoid.md) is reached its goal, _false_ if the
walk timed out before the goal could be reached.


**Security:** None

**Capabilities:** ["AvatarBehavior"]

### Humanoid.PlatformStanding

Fires when the [Humanoid](Humanoid.md) enters or leaves the `PlatformStanding`
[HumanoidStateType](../enums/HumanoidStateType.md).


This event fires when the [Humanoid](Humanoid.md) enters or leaves the
`PlatformStanding` [HumanoidStateType](../enums/HumanoidStateType.md).

Whilst the [Humanoid](Humanoid.md) is in the `PlatformStanding` state, the
[Humanoid.PlatformStand](Humanoid.md) property will be _true_.

Whilst [Humanoid.PlatformStand](Humanoid.md) is set to _true_, the
[Humanoid](Humanoid.md) will be unable to move. For more information please see
the page for [Humanoid.PlatformStand](Humanoid.md).

The PlatformStand [HumanoidStateType](../enums/HumanoidStateType.md) was associated with the now
disabled [Platform](Platform.md) part. Despite this, it can still be used by
developers.


**Parameters**

- active (`boolean`): Whether the [Humanoid](Humanoid.md) is entering or leaving the
`PlatformStanding` [HumanoidStateType](../enums/HumanoidStateType.md).


**Security:** None

**Capabilities:** ["AvatarBehavior"]

### Humanoid.Ragdoll

Fires when the [Humanoid](Humanoid.md) enters or leaves the `Ragdoll`
[HumanoidStateType](../enums/HumanoidStateType.md).


This event fires when the [Humanoid](Humanoid.md) enters or leaves the `Ragdoll`
[HumanoidStateType](../enums/HumanoidStateType.md).

The `active` parameter will have the value `true` or `false` to indicate
entering or leaving.

Use [Humanoid:SetStateEnabled()](Humanoid.md) to disable the GettingUp state to
stay in the Ragdoll state.

See also:

- [Humanoid.FallingDown](Humanoid.md) for the [Humanoid](Humanoid.md) event connected
  with the `FallingDown` state, which behaves similarly to `Ragdoll`


**Parameters**

- active (`boolean`): Whether the [Humanoid](Humanoid.md) is entering or leaving the `Ragdoll`
[HumanoidStateType](../enums/HumanoidStateType.md).


**Security:** None

**Capabilities:** ["AvatarBehavior"]

### Humanoid.Running

Fires when the speed at which a [Humanoid](Humanoid.md) is running changes.


This event fires when the speed at which a [Humanoid](Humanoid.md) is running
changes.

While running [Humanoids](Humanoid.md) cover, on average, their
[Humanoid.WalkSpeed](Humanoid.md) in studs per second.

When the [Humanoid](Humanoid.md) stops running this event will fire with a speed
of 0.

See also:

- For swimming and climbing see the [Humanoid.Swimming](Humanoid.md) and
  [Humanoid.Climbing](Humanoid.md) events
- You can also detect when a [Humanoid](Humanoid.md) is running using the
  [Humanoid.StateChanged](Humanoid.md) event


**Code Samples:** ["Humanoid-Running1"]

**Parameters**

- speed (`float`): The speed at which the [Humanoid](Humanoid.md) is running.


**Security:** None

**Capabilities:** ["AvatarBehavior"]

### Humanoid.Seated

Fired when a [Humanoid](Humanoid.md) either sits in a [Seat](Seat.md) or
[VehicleSeat](VehicleSeat.md) or gets up.


This event fires when a [Humanoid](Humanoid.md) either sits in or gets up from a
[Seat](Seat.md) or [VehicleSeat](VehicleSeat.md).

When a character comes into contact with a seat, they are attached to the
seat and a sitting animation plays. For more information on this, see the
[Seat](Seat.md) page.

- If the character is sitting down, the `active` parameter will be
  **true** and `currentSeatPart` will be the seat they are currently
  sitting in.
- If the character got up from a seat, the `active` parameter will be
  **false** and `currentSeatPart` will be `nil`.

See also:

- [Humanoid.Sit](Humanoid.md), which indicates if a Humanoid is currently sitting
- [Humanoid.SeatPart](Humanoid.md), which indicates the seat a Humanoid is
  currently sitting in, if any.


**Code Samples:** ["finding-a-player-s-seat"]

**Parameters**

- active (`boolean`): True if the [Humanoid](Humanoid.md) is sitting down.


- currentSeatPart (`BasePart`): The seat the [Humanoid](Humanoid.md) is sat in if it is sitting down.


**Security:** None

**Capabilities:** ["AvatarBehavior"]

### Humanoid.StateChanged

Fires when the state of the [Humanoid](Humanoid.md) is changed.


This event fires when the state of the [Humanoid](Humanoid.md) is changed.

As there is no "idle" humanoid state, you should instead use the
[Humanoid.Running](Humanoid.md) event or listen to the
[RootPart](Humanoid.md) part's
[Velocity](BasePart.md) to work out when the [Humanoid](Humanoid.md)
is standing still.

#### See Also

- [Humanoid:GetState()](Humanoid.md) and [Humanoid:ChangeState()](Humanoid.md) to get
  and set the state.
- [Humanoid:SetStateEnabled()](Humanoid.md) to enable and disable specific
  states.


**Code Samples:** ["jumping-particles", "jump-cooldown"]

**Parameters**

- old (`HumanoidStateType`): The humanoid's previous state type.


- new (`HumanoidStateType`): The humanoid's current state type.


**Security:** None

**Capabilities:** ["AvatarBehavior"]

### Humanoid.StateEnabledChanged

Fires when [Humanoid:SetStateEnabled()](Humanoid.md) is called on the
[Humanoid](Humanoid.md).


The StateEnableChanged event fires when [Humanoid:SetStateEnabled()](Humanoid.md)
is called on the [Humanoid](Humanoid.md).

Parameters include the [HumanoidStateType](../enums/HumanoidStateType.md) in question along with a
bool indicating if this state is now enabled.

See also:

- To find if a state is currently enabled, use
  [Humanoid:GetStateEnabled()](Humanoid.md)
- To listen to [Humanoid](Humanoid.md) state changes use
  [Humanoid.StateChanged](Humanoid.md)


**Code Samples:** ["humanoid-state-change-detector"]

**Parameters**

- state (`HumanoidStateType`): The [HumanoidStateType](../enums/HumanoidStateType.md) for which the enabled state has been
changed.


- isEnabled (`boolean`): True if the state is now enabled.


**Security:** None

**Capabilities:** ["AvatarBehavior"]

### Humanoid.StatusAdded

Fired when a status is added to the Humanoid.


The StatusAdded event fires when a status is added to the Humanoid.


**Code Samples:** ["Humanoid-StatusAdded1"]

**Parameters**

- status (`Status`): The name of the status that was added.


**Tags:** ["Deprecated"]

**Deprecation Message:** This item is deprecated, as it was a part of the unfinished RbxStatus
library which would have allowed you to add conditions to a Humanoid. Do
not use it for new work.


**Security:** None

### Humanoid.StatusRemoved

Fired when a status is removed from the Humanoid.


The StatusRemoved event fires when a status is removed from the Humanoid.


**Code Samples:** ["Humanoid-StatusRemoved1"]

**Parameters**

- status (`Status`): The name of the status that was removed.


**Tags:** ["Deprecated"]

**Deprecation Message:** This item is deprecated, as it was a part of the unfinished RbxStatus
library which would have allowed you to add conditions to a Humanoid. Do
not use it for new work.


**Security:** None

### Humanoid.Strafing

Fires when the [Humanoid](Humanoid.md) enters or leaves the `StrafingNoPhysics`
[HumanoidStateType](../enums/HumanoidStateType.md).


This event does not fire when the [Humanoid](Humanoid.md) is strafing and should
not be used by developers

This event is fired when the [Humanoid](Humanoid.md) enters or leaves the
`StrafingNoPhysics` [HumanoidStateType](../enums/HumanoidStateType.md).

When the [Humanoid](Humanoid.md) enters the `StrafingNoPhysics` state this event
will fire with an _active_ parameter of _true_. The event will fire again
with _active_ equal to _false_ when the [Humanoid](Humanoid.md) leaves the
`StrafingNoPhysics` state.

This event is associated with the `StrafingNoPhysics` [Humanoid](Humanoid.md)
state and does **not** fire when the [Humanoid](Humanoid.md) is moving
perpendicular to the direction it is facing. This state is currently
unused, if it is set using [Humanoid:ChangeState()](Humanoid.md) the state will
revert to `RunningNoPhysics`.


**Parameters**

- active (`boolean`): Whether the [Humanoid](Humanoid.md) is entering or leaving the
`StrafingNoPhysics` [HumanoidStateType](../enums/HumanoidStateType.md).


**Security:** None

**Capabilities:** ["AvatarBehavior"]

### Humanoid.Swimming

Fires when the speed at which a [Humanoid](Humanoid.md) is swimming in
[Terrain](Terrain.md) water changes.


This event fires when the speed at which a [Humanoid](Humanoid.md) is swimming in
[Terrain](Terrain.md) water changes.

[Humanoids](Humanoid.md) swim at 87.5% of their
[Humanoid.WalkSpeed](Humanoid.md).

This event will not always fire with a speed of 0 when the
[Humanoid](Humanoid.md) stops swimming.

See also:

- For running and climbing see the [Humanoid.Running](Humanoid.md) and
  [Humanoid.Climbing](Humanoid.md) events
- You can also detect when a [Humanoid](Humanoid.md) is swimming using the
  [Humanoid.StateChanged](Humanoid.md) event
- You can disable swimming using the [Humanoid:SetStateEnabled()](Humanoid.md)
  function


**Parameters**

- speed (`float`): The speed the [Humanoid](Humanoid.md) is currently swimming at.


**Security:** None

**Capabilities:** ["AvatarBehavior"]

### Humanoid.Touched

Fires when one of the humanoid's limbs come in contact with another
[BasePart](BasePart.md).


This event fires when one of the humanoid's limbs comes in contact with
another [BasePart](BasePart.md). The [BasePart](BasePart.md) which the limb is touching,
along with the limb itself, is given.

This event will not fire when limbs belonging to the [Humanoid](Humanoid.md) come
into contact with themselves.

#### Alternatives

Although the [Humanoid.Touched](Humanoid.md) event is useful, you should consider
if there are alternatives that better suit your needs.

- In most cases, it's advised to connect a [BasePart.Touched](BasePart.md) event
  for [BaseParts](BasePart.md) of interest instead, as the
  [Humanoid.Touched](Humanoid.md) event will constantly fire when the humanoid is
  moving. For example, in a dodgeball game, it would be more practical to
  connect a [Touched](BasePart.md) event for the balls rather
  than use [Humanoid.Touched](Humanoid.md).
- When trying to work out when the [Humanoid](Humanoid.md) has landed on the
  ground, the [Humanoid.StateChanged](Humanoid.md) event is more suitable.
  Alternatively, you can check [Humanoid.FloorMaterial](Humanoid.md) to see if
  the humanoid is standing on any non-air material.

#### Notes

- Connecting to this event will cause a [TouchTransmitter](TouchTransmitter.md) to be
  created in every limb.
- There is currently no equivalent of [BasePart.TouchEnded](BasePart.md) for
  [Humanoids](Humanoid.md).


**Code Samples:** ["midas-touch-2"]

**Parameters**

- touchingPart (`BasePart`): The [BasePart](BasePart.md) the [Humanoid](Humanoid.md) has come in contact with.


- humanoidPart (`BasePart`): The limb of the [Humanoid](Humanoid.md) that has been touched.


**Security:** None

**Capabilities:** ["AvatarBehavior"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20G-I.md#humanoid) — 92 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
