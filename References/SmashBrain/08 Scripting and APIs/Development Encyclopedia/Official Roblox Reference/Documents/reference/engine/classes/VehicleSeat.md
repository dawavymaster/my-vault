---
title: VehicleSeat — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/VehicleSeat.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/VehicleSeat.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# VehicleSeat

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/VehicleSeat.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A seat object that can be used to control a vehicle.


The `VehicleSeat` objects welds a player to the seat when the player touches
the seat. It then forwards the movement inputs to any connected motor joints,
allowing control of a vehicle.

While `VehicleSeat` is great for making simple vehicles they do have some
limitations. Movement control will only detect motors connected directly to
the vehicle seat, or through another rigid connection. This means that if you
have a wheel connected to a beam which is then welded to the seat it will work
fine, however if you have the wheel connected to a part, which is connected by
a hinge to the rest of the car, it will not work.


**Inherits:** [BasePart](BasePart.md)

**Memory Category:** Instances

## Properties

### VehicleSeat.AreHingesDetected

Displays how many hinges are detected by the `VehicleSeat`. Useful for
debugging vehicle designs.


Displays how many hinges are detected by the `VehicleSeat`. Useful for
debugging vehicle designs.


**Type:** int

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Control

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Basic", "AvatarBehavior"]

### VehicleSeat.Disabled

Toggles whether the `VehicleSeat` is active or not.


Toggles whether the `VehicleSeat` is active or not. If the seat is
disabled, it will not automatically weld a character to it on collision
and will not allow a character to control the connected vehicle.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Control

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic", "AvatarBehavior"]

**Simulationaccess:** true

### VehicleSeat.HeadsUpDisplay

If `true`, a UI speed bar will be displayed on screen that tells you what
speed the vehicle is moving at.


If `true`, a UI speed bar will be displayed on screen that tells you what
speed the vehicle is moving at.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Control

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic", "AvatarBehavior"]

### VehicleSeat.MaxSpeed

The maximum speed that can be attained.


The maximum speed that can be attained.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Control

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic", "AvatarBehavior"]

**Simulationaccess:** true

### VehicleSeat.Occupant

The [Humanoid](Humanoid.md) that is sitting in the seat.


The [Humanoid](Humanoid.md) that is sitting in the seat.


**Type:** Humanoid

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Control

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Basic", "AvatarBehavior"]

**Simulationaccess:** true

### VehicleSeat.Steer

The direction of movement, tied to left and right movement inputs.


The direction of movement, tied to left and right movement inputs. Can be
either `1` (right), `0` (straight), or `-1` (left). Will refresh back to
`0` unless constantly set.


**Type:** int

**Tags:** ["NotReplicated"]

**Deprecation Message:** This property is no longer replicated and has been deprecated in favor of
`Class.VehicleSeat.SteerFloat|SteerFloat` which is a float variant and
should be used instead.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Control

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic", "AvatarBehavior"]

**Simulationaccess:** true

### VehicleSeat.SteerFloat

The left-to-right movement float, tied to left and right movement inputs.


The left-to-right movement float, tied to left and right movement inputs.
Can range between `1` (right) and `-1` (left). Will refresh back to `0`
(straight) unless constantly set.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Control

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic", "AvatarBehavior"]

**Simulationaccess:** true

### VehicleSeat.Throttle

The direction of throttle, tied to forward and backward movement inputs.


The direction of throttle, tied to forward and backward movement inputs.
Can be either `1` (forward), `0` (null), or `-1` (reverse). Will refresh
back to `0` unless constantly set.


**Type:** int

**Tags:** ["NotReplicated"]

**Deprecation Message:** This property is not longer replicated and has been deprecated in favor of
`Class.VehicleSeat.ThrottleFloat|ThrottleFloat` which is a float variant
and should be used instead.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Control

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic", "AvatarBehavior"]

**Simulationaccess:** true

### VehicleSeat.ThrottleFloat

The forward-to-reverse throttle float, tied to forward and backward
movement inputs.


The forward-to-reverse throttle float, tied to forward and backward
movement inputs. Can range between `1` (forward) and `-1` (reverse). Will
refresh back to `0` (null) unless constantly set.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Control

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic", "AvatarBehavior"]

**Simulationaccess:** true

### VehicleSeat.Torque

How fast the vehicle will be able to attain
[MaxSpeed](VehicleSeat.md).


How fast the vehicle will be able to attain
[MaxSpeed](VehicleSeat.md). The greater the number, the faster
it will reach the maximum speed.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Control

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic", "AvatarBehavior"]

**Simulationaccess:** true

### VehicleSeat.TurnSpeed

The speed at which the vehicle will turn. Higher numbers can cause
problems and are not necessarily better.


The speed at which the vehicle will turn. Higher numbers can cause
problems and are not necessarily better.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Control

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic", "AvatarBehavior"]

**Simulationaccess:** true

## Methods

### VehicleSeat:Sit

Forces the character with the specified [Humanoid](Humanoid.md) to sit in the
`VehicleSeat`.


Forces the character with the specified [Humanoid](Humanoid.md) to sit in the
`VehicleSeat`.


**Parameters**

- humanoid (`Instance`): The [Humanoid](Humanoid.md) being forced to sit in the `VehicleSeat`.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic", "AvatarBehavior"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20T-Z.md#vehicleseat) — 7 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
