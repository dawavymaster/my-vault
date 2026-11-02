---
title: GroundController — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/GroundController.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GroundController.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# GroundController

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GroundController.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

The [ControllerBase](ControllerBase.md) that moves a [ControllerManager](ControllerManager.md) character
while it is walking or standing on the ground.


[GroundController](GroundController.md) is the [ControllerBase](ControllerBase.md) that a
[ControllerManager](ControllerManager.md) activates when its character is moving along or
standing on the ground. It keeps the [ControllerManager.RootPart](ControllerManager.md)
hovering at [GroundController.GroundOffset](GroundController.md) above the detected floor,
drives locomotion toward the manager's target velocity (ramped by
[GroundController.AccelerationTime](GroundController.md) and
[GroundController.DecelerationTime](https://create.roblox.com/docs/reference/engine/classes/GroundController.md%29), keeps the root part upright, and
turns it toward the [ControllerManager.FacingDirection](ControllerManager.md). Ground friction
comes from the floor material and this controller's
[GroundController.Friction](GroundController.md) and [GroundController.FrictionWeight](GroundController.md).
Parent one to a [ControllerManager](ControllerManager.md) to supply on-ground movement; the
manager selects it through [ControllerManager.ActiveController](ControllerManager.md) and
activates one controller at a time.


**Inherits:** [ControllerBase](ControllerBase.md)

**Memory Category:** Instances

## Properties

### GroundController.AccelerationTime

Estimated time taken to reach the desired speed.


Estimated time (in seconds) taken to reach the desired speed after walking
input begins. The character will accelerate linearly at the computed rate,
impacted by friction, so a given time may be less accurate with lower
friction.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Movement

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

**Simulationaccess:** true

### GroundController.BalanceMaxTorque

The maximum torque used to keep the [ControllerManager.RootPart](ControllerManager.md)
aligned upright.


The maximum torque used to keep the [ControllerManager.RootPart](ControllerManager.md)
aligned upright. When misaligned, this amount of torque is applied to
reach the [BalanceSpeed](GroundController.md) and realign
the root part. A higher torque means more force is required to cause the
root part to tilt. A lower torque means it's easer for the root part to
get knocked over when running into things. This property is hidden and has
no effect when [ControllerBase.BalanceRigidityEnabled](ControllerBase.md) is true.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Balance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

**Simulationaccess:** true

### GroundController.BalanceSpeed

The maximum angular speed used to align the
[ControllerManager.RootPart](ControllerManager.md) upright.


The maximum angular speed used to align the
[ControllerManager.RootPart](ControllerManager.md) upright. A lower value means it takes
longer for the root part to recover to the upright position when
misaligned. A higher value results in a quicker recovery.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Balance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

**Simulationaccess:** true

### GroundController.DecelerationTime

Estimated time taken to reach a complete stop from full speed.


Estimated time (in seconds) taken to reach a complete stop from full speed
after walking input ends. The character will decelerate linearly at the
computed rate, impacted by friction, so a given time may be less accurate
with lower friction.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Movement

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

**Simulationaccess:** true

### GroundController.Friction

The coefficient of friction of the character on the ground.


The coefficient of friction for the character at the point between it and
the ground. Determines how much force is available for locomotion or to
keep the character stationary on slopes.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Movement

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

**Simulationaccess:** true

### GroundController.FrictionWeight

Amount the character's friction is weighed against the ground friction.


Amount the character's friction is weighed against the ground friction,
equal in behavior to the
[FrictionWeight](../datatypes/PhysicalProperties.md) data type of
[BasePart.CustomPhysicalProperties](BasePart.md). Higher values mean more of a
part's [Friction](../datatypes/PhysicalProperties.md) will be used.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Movement

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

**Simulationaccess:** true

### GroundController.GroundOffset

The target distance above the ground to keep the
[ControllerManager.RootPart](ControllerManager.md) at.


The target distance above the
[ControllerManager.GroundSensor.HitPosition](ControllerManager.md) to keep the
[ControllerManager.RootPart](ControllerManager.md) at. If the root part is below this
offset from the ground, a force is applied to raise up to this height. If
it's above, nothing happens.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Movement

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

**Simulationaccess:** true

### GroundController.TurnSpeedFactor

The value multiplied by the [ControllerManager.BaseTurnSpeed](ControllerManager.md).


The value multiplied by the [ControllerManager.BaseTurnSpeed](ControllerManager.md) to
determine the final target angular velocity while this controller is
active. The angular velocity is applied when turning towards the
[ControllerManager.FacingDirection.](ControllerManager.md)


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Movement

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

**Simulationaccess:** true

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20G-I.md#groundcontroller) — 8 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
