---
title: AirController — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/AirController.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AirController.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# AirController

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AirController.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A physics character controller that governs movement while a character is
airborne.


An [AirController](AirController.md) is a [ControllerBase](ControllerBase.md) that a
[ControllerManager](ControllerManager.md) uses to drive a character's physics-based movement
while it is airborne, such as while jumping or falling. While it is the
manager's [ActiveController](ControllerManager.md), it
keeps the character balanced upright, turns it toward the
[ControllerManager.FacingDirection](ControllerManager.md), and moves it horizontally toward
the [ControllerManager.MovingDirection](ControllerManager.md). Uprighting is tuned with
[BalanceMaxTorque](AirController.md) and
[BalanceSpeed](AirController.md), turning with
[TurnMaxTorque](AirController.md) and
[TurnSpeedFactor](AirController.md), and horizontal movement
with [MoveMaxForce](AirController.md). An [AirController](AirController.md)
only functions when parented to a [ControllerManager](ControllerManager.md).


**Inherits:** [ControllerBase](ControllerBase.md)

**Memory Category:** Instances

## Properties

### AirController.BalanceMaxTorque

The maximum torque the character can use to remain balanced upright.


The maximum torque the character can use to remain balanced upright. When
misaligned, this amount of torque is applied to reach the
[BalanceSpeed](AirController.md) and realign the character.
A higher torque means more force is required to cause the character to
tilt. A lower torque means it's easer for the character to flip in the
air. This property is hidden and has no effect when
[ControllerBase.BalanceRigidityEnabled](ControllerBase.md) is true.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Balance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

**Simulationaccess:** true

### AirController.BalanceSpeed

The maximum angular speed used to align the character upright.


The maximum angular speed used to align the character upright. A lower
value means it takes longer for the character to recover to the upright
position when misaligned. A higher value results in a quicker recovery.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Balance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

**Simulationaccess:** true

### AirController.MaintainAngularMomentum

Determines whether angular momentum is preserved when input has stopped.


Determines whether angular momentum is preserved when input has stopped.
If false, the character will apply
[TurningMaxTorque](AirController.md) to bring the
angular velocity toward 0 when there is no input.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Turn

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

**Simulationaccess:** true

### AirController.MaintainLinearMomentum

Determines whether linear momentum is preserved when input has stopped.


Determines whether linear momentum is preserved when input has stopped. If
false, the character will apply
[MoveMaxForce](AirController.md) to bring the linear
velocity towards 0 when there is no input.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Movement

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

**Simulationaccess:** true

### AirController.MoveMaxForce

The maximum force that can be applied on the
[ControllerManager.RootPart](ControllerManager.md) for moving in the
[ControllerManager.MovingDirection](ControllerManager.md).


The maximum force that can be applied on the
[ControllerManager.RootPart](ControllerManager.md) for moving in the
[ControllerManager.MovingDirection](ControllerManager.md). This affects how quickly
different target linear velocities are reached and how quick the linear
acceleration is if
[MaintainLinearMomentum](AirController.md) is
off.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Movement

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

**Simulationaccess:** true

### AirController.TurnMaxTorque

The maximum torque that can be applied on the
[ControllerManager.RootPart](ControllerManager.md) for turning towards the
[ControllerManager.FacingDirection](ControllerManager.md).


The maximum torque that can be applied on the
[ControllerManager.RootPart](ControllerManager.md) for turning towards the
[ControllerManager.FacingDirection](ControllerManager.md). This effects how quickly
different target angular velocities are reached and how quick angular
deceleration is if
[MaintainAngularMomentum](AirController.md) is
off.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Turn

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

**Simulationaccess:** true

### AirController.TurnSpeedFactor

The value multiplied by the [ControllerManager.BaseTurnSpeed](ControllerManager.md).


The value multiplied by the [ControllerManager.BaseTurnSpeed](ControllerManager.md) to
determine the final target angular velocity while this controller is
active. The angular velocity is applied when turning towards the
[ControllerManager.FacingDirection](ControllerManager.md).


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Turn

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

**Simulationaccess:** true

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#aircontroller) — 7 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
