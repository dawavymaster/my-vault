---
title: Motor — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/Motor.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Motor.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Motor

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Motor.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Makes a movable [JointInstance](JointInstance.md) between two parts.


An object used to make movable [JointInstance](JointInstance.md) between two Parts.


**Inherits:** [JointInstance](JointInstance.md)

**Descendants:** [Motor6D](Motor6D.md)

**Memory Category:** BaseParts

## Properties

### Motor.CurrentAngle

Displays the current rotation of the motor in radians.


Displays the current rotation of the motor in radians.


**Type:** float

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["Physics"]

### Motor.DesiredAngle

The desired angle to turn the motor to in radians.


The desired angle to turn the motor to in radians. The motor will attempt
to reach this angle (provided [Motor.MaxVelocity](Motor.md) is greater than 0.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

### Motor.MaxVelocity

The maximum velocity the motor can use to reach [Motor.DesiredAngle](Motor.md)
measured in radians per physics frame (1/60th of a second).


The maximum velocity the motor can use to reach [Motor.DesiredAngle](Motor.md)
measured in radians per physics frame (1/60th of a second).


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

## Methods

### Motor:SetDesiredAngle

Sets [Motor.DesiredAngle](Motor.md) of the motor.


Sets [Motor.DesiredAngle](Motor.md) of the motor.


**Parameters**

- value (`float`): The target angle, in radians, to set as the motor's
[Motor.DesiredAngle](Motor.md).


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Physics"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20J-M.md#motor) — 2 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
