---
title: ClimbController — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/ClimbController.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ClimbController.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ClimbController

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ClimbController.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A physics character controller that moves its
[ControllerManager.RootPart](ControllerManager.md) along a climbable surface, such as a
ladder.


[ClimbController](ClimbController.md) is a [ControllerBase](ControllerBase.md) that produces climbing
movement for a physics-based character. When it is assigned as the
[ControllerManager.ActiveController](ControllerManager.md) of a [ControllerManager](ControllerManager.md), the
manager applies constraints each simulation step that move the
[ControllerManager.RootPart](ControllerManager.md) across the climbed surface while keeping it
upright and aligned to that surface. Movement follows the surface reported by
the manager's climb sensor ([ControllerManager.ClimbSensor](https://create.roblox.com/docs/reference/engine/classes/ControllerManager.md%29); if the
manager has no climb sensor detecting a surface, the controller has no effect.
The direction and target speed come from the requested move velocity scaled by
[ControllerBase.MoveSpeedFactor](ControllerBase.md), while the
[ClimbController.MoveMaxForce](ClimbController.md), [ClimbController.BalanceSpeed](ClimbController.md),
and [ClimbController.BalanceMaxTorque](ClimbController.md) properties tune how forcefully
and how quickly the root part moves and re-aligns.


**Inherits:** [ControllerBase](ControllerBase.md)

**Memory Category:** Instances

## Properties

### ClimbController.AccelerationTime

Currently unused; reserved for future climb acceleration ramp timing.


This property currently has **no runtime effect**. `ClimbController`
derives target speed from the requested move velocity and
[ControllerBase.MoveSpeedFactor](ControllerBase.md) and does not read
`AccelerationTime`.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Movement

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

**Simulationaccess:** true

### ClimbController.BalanceMaxTorque

The maximum torque used to keep the [ControllerManager.RootPart](ControllerManager.md)
aligned upright and aligned to the climbed surface.


The maximum torque used to keep the [ControllerManager.RootPart](ControllerManager.md)
aligned upright and aligned to the
[ControllerManager.ClimbSensor.HitNormal](ControllerManager.md). When misaligned, this
amount of torque is applied to reach the
[BalanceSpeed](ClimbController.md) and realign the root
part. A higher torque means more force is required to cause the root part
to tilt. This property is hidden and has no effect when
[ControllerBase.BalanceRigidityEnabled](ControllerBase.md) is true.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Balance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

**Simulationaccess:** true

### ClimbController.BalanceSpeed

The maximum angular speed used to align the
[ControllerManager.RootPart](ControllerManager.md) upright and with the climbed surface.


The maximum angular speed used to align the
[ControllerManager.RootPart](ControllerManager.md) upright and aligned to the
[ControllerManager.ClimbSensor.HitNormal](ControllerManager.md). A lower value means it
takes longer for the root part to recover to the align position when
misaligned. A higher value results in a quicker recovery.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Balance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

**Simulationaccess:** true

### ClimbController.MoveMaxForce

The maximum force used by the climbing "motor" to move the
[ControllerManager.RootPart](ControllerManager.md) or keep it stationary.


The maximum force used by the climbing "motor" to move the
[ControllerManager.RootPart](ControllerManager.md) or keep it stationary.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Movement

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

**Simulationaccess:** true

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#climbcontroller) — 3 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
