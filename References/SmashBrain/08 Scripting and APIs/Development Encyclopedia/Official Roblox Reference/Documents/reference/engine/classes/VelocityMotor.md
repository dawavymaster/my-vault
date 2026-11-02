---
title: VelocityMotor — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/VelocityMotor.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/VelocityMotor.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# VelocityMotor

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/VelocityMotor.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A [Motor](Motor.md)-like [JointInstance](JointInstance.md) that forms its connection using a
[MotorFeature](MotorFeature.md) and a [Hole](Hole.md).


The VelocityMotor is a special type of joint that works similarly to a
[Motor](Motor.md), but it uses a [MotorFeature](MotorFeature.md) and a [Hole](Hole.md) to create
the connection. In order for this object to work correctly:

- The VelocityMotor must be parented inside of a [MotorFeature](MotorFeature.md)
- The [MotorFeature](MotorFeature.md) needs to be parented inside of a [BasePart](BasePart.md)
- A [Hole](Hole.md) needs to be parented inside of another [BasePart](BasePart.md)
- The VelocityMotor's [VelocityMotor.Hole](VelocityMotor.md) property should be assigned
  to the hole you parented inside of the other part.


**Inherits:** [JointInstance](JointInstance.md)

**Memory Category:** BaseParts

## Properties

### VelocityMotor.CurrentAngle

Displays the angle that the motor is at in radians.


Displays the angle that the motor is at in radians.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

### VelocityMotor.DesiredAngle

The desired angle to be reached. The motor will attempt to reach this
angle.


The desired angle to be reached. The motor will attempt to reach this
angle.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

### VelocityMotor.Hole

The [Hole](Hole.md) linked to this VelocityMotor.


The [Hole](Hole.md) linked to this VelocityMotor.


**Type:** Hole

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

### VelocityMotor.MaxVelocity

The maximum amount of velocity able to be reached.


The maximum amount of velocity able to be reached.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)
