---
title: SwimController — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/SwimController.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SwimController.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# SwimController

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SwimController.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

The [ControllerBase](ControllerBase.md) that moves a [ControllerManager](ControllerManager.md) character
while it is swimming.


[SwimController](SwimController.md) is the [ControllerBase](ControllerBase.md) that a
[ControllerManager](ControllerManager.md) activates to move a physics-based character while it
is swimming. When it is the manager's
[ControllerManager.ActiveController](ControllerManager.md), it drives the
[ControllerManager.RootPart](ControllerManager.md) toward the manager's target velocity
(scaled by [ControllerBase.MoveSpeedFactor](https://create.roblox.com/docs/reference/engine/classes/ControllerBase.md%29), pitches the character to
face the [ControllerManager.FacingDirection](ControllerManager.md), and rolls it to keep it
oriented in the water. Pitch rotation is tuned with
[SwimController.PitchMaxTorque](SwimController.md) and
[SwimController.PitchSpeedFactor](SwimController.md), and roll with
[SwimController.RollMaxTorque](SwimController.md) and
[SwimController.RollSpeedFactor](SwimController.md), with the speed factors scaled by
[ControllerManager.BaseTurnSpeed](ControllerManager.md). A [SwimController](SwimController.md) only
functions when parented to a [ControllerManager](ControllerManager.md).


**Inherits:** [ControllerBase](ControllerBase.md)

**Memory Category:** Instances

## Properties

### SwimController.PitchMaxTorque

The maximum torque used to rotate to the desired pitch.


The maximum torque used to rotate on the local **X** axis to the desired
pitch orientation. Has no effect if [ControllerBase.RigidityEnabled](ControllerBase.md)
is true.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Balance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

**Simulationaccess:** true

### SwimController.PitchSpeedFactor

Multiplied by [ControllerManager.BaseTurnSpeed](ControllerManager.md) to determine the
maximum angular velocity for pitch.


Multiplied by [ControllerManager.BaseTurnSpeed](ControllerManager.md) to determine the
maximum angular velocity rotating on the local **X** axis. Has no effect
if [ControllerBase.RigidityEnabled](ControllerBase.md) is true.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Balance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

**Simulationaccess:** true

### SwimController.RollMaxTorque

The maximum torque applied to rotate to the desired roll.


The maximum torque applied to rotate on the local **Z** axis to the
desired roll orientation. Has no effect if
[ControllerBase.RigidityEnabled](ControllerBase.md) is true.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Balance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

**Simulationaccess:** true

### SwimController.RollSpeedFactor

Multiplied by [ControllerManager.BaseTurnSpeed](ControllerManager.md) to determine the
maximum angular velocity for roll.


Multiplied by [ControllerManager.BaseTurnSpeed](ControllerManager.md) to determine the
maximum angular velocity rotating on the local **Z** axis. Has no effect
if [ControllerBase.RigidityEnabled](ControllerBase.md) is true.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Balance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

**Simulationaccess:** true

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20Q-S.md#swimcontroller) — 4 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
