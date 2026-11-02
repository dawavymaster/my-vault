---
title: ControllerManager — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/ControllerManager.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ControllerManager.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ControllerManager

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ControllerManager.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Manages simulated motion control for its assigned
[ControllerManager.RootPart](ControllerManager.md) .


The [ControllerManager](ControllerManager.md) instance manages simulated motion control for
its assigned [ControllerManager.RootPart](ControllerManager.md). It can be used to build a
physics-based character controller.


**Inherits:** [Instance](Instance.md)

**Memory Category:** Instances

## Properties

### ControllerManager.ActiveController

The [ControllerBase](ControllerBase.md) that is set to be activated on the character.


The [ControllerBase](ControllerBase.md) that is set to be activated on the character.
It does not guarantee that the specified [ControllerBase](ControllerBase.md) is, in
fact, active. If the [ControllerBase](ControllerBase.md) cannot be activated for
whatever reason, such as being outside of the character's
[WorldRoot](WorldRoot.md) or no [Part](Part.md) being found to use as the floor for a
[GroundController](GroundController.md), it will remain set and the
[ControllerManager](ControllerManager.md) will attempt to activate it in the next frame.
This property can be set to `nil` to disable the physics controller.


**Type:** ControllerBase

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarBehavior"]

**Simulationaccess:** true

### ControllerManager.BaseMoveSpeed

The base linear movement speed used by all controllers.


The base linear movement speed used by all controllers. Controllers
individually customize speed by setting the
[ControllerBase.MoveSpeedFactor](ControllerBase.md) property.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarBehavior"]

**Simulationaccess:** true

### ControllerManager.BaseTurnSpeed

The base angular turning speed used by all controllers.


The base angular turning speed used by all controllers to align the
character to face the desired direction.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarBehavior"]

**Simulationaccess:** true

### ControllerManager.ClimbSensor

A reference to the sensor data used while a [ClimbController](ClimbController.md) is
active.


A reference to the sensor data used while a [ClimbController](ClimbController.md) is
active. A [ClimbController](ClimbController.md) will use the
[ControllerPartSensor.HitPart](ControllerPartSensor.md),
[ControllerPartSensor.HitFrame](ControllerPartSensor.md), and
[ControllerPartSensor.HitNormal](ControllerPartSensor.md) for climb movement computations.
Typically a [ControllerPartSensor](ControllerPartSensor.md) set to [SensorMode.Ladder](../enums/SensorMode.md)
is used here. Otherwise, you can override the sensor's outputs to direct
what sensor data you want the [ClimbController](ClimbController.md) to use.


**Type:** ControllerSensor

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarBehavior"]

**Simulationaccess:** true

### ControllerManager.FacingDirection

The unit vector describing the desired direction to face.


The unit vector describing the desired direction to face. Aligns the
[LookVector](../datatypes/CFrame.md) of the
[ControllerManager.RootPart](ControllerManager.md) to this. Any [Vector3](../datatypes/Vector3.md)
assigned will be automatically unitized.


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Input

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarBehavior"]

**Simulationaccess:** true

### ControllerManager.GroundSensor

A reference to the sensor data used while a [GroundController](GroundController.md) is
active.


A reference to the sensor data used while a [GroundController](GroundController.md) is
active. A [GroundController](GroundController.md) will use the
[ControllerPartSensor.HitPart](ControllerPartSensor.md),
[ControllerPartSensor.HitFrame](ControllerPartSensor.md), and
[ControllerPartSensor.HitNormal](ControllerPartSensor.md) for ground movement computations.
Typically a [ControllerPartSensor](ControllerPartSensor.md) set to [SensorMode.Floor](../enums/SensorMode.md) is
used here. Otherwise, you can override the sensor's outputs to direct what
sensor data you want the [GroundController](GroundController.md) to use.


**Type:** ControllerSensor

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarBehavior"]

**Simulationaccess:** true

### ControllerManager.MovingDirection

The vector describing the desired direction to move in.


The vector describing the desired direction to move in, with a magnitude
between 0 and 1. This is multiplied by
[BaseMoveSpeed](ControllerManager.md) to determine a final
target move velocity. The [RootPart](ControllerManager.md) will
attempt to move in this direction based on the rules defined by the
[ActiveController](ControllerManager.md).


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Input

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarBehavior"]

**Simulationaccess:** true

### ControllerManager.RootPart

The [BasePart](BasePart.md) where the controller's forces and torques are
applied.


The [BasePart](BasePart.md) where the controller's forces and torques are
applied. With a typical [Humanoid](Humanoid.md)-based character, the
[Humanoid.RootPart](Humanoid.md) is assigned as the
[ControllerManager.RootPart](ControllerManager.md).


**Type:** BasePart

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarBehavior"]

**Simulationaccess:** true

### ControllerManager.UpDirection

The unit vector describing the up direction for the character.


The unit vector describing the up direction for the character, which
defaults to `(0, 1, 0)` (world up). Controllers under this
[ControllerManager](ControllerManager.md) use it to keep the
[RootPart](ControllerManager.md) upright and to orient
direction-dependent forces. For example, a [GroundController](GroundController.md)
applies levitation and balancing forces along this direction, while an
[AirController](AirController.md) and [SwimController](SwimController.md) align the character to
it. Any [Vector3](../datatypes/Vector3.md) assigned is automatically unitized; a zero,
`NaN`, or infinite value is ignored.


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Input

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarBehavior"]

**Simulationaccess:** true

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#controllermanager) — 9 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
