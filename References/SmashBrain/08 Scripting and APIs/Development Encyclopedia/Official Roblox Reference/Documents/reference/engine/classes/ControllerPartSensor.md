---
title: ControllerPartSensor — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/ControllerPartSensor.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ControllerPartSensor.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ControllerPartSensor

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ControllerPartSensor.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A [SensorBase](SensorBase.md) that outputs data about another [BasePart](BasePart.md) based on
[Humanoid](Humanoid.md) floor and ladder detection logic.


A [SensorBase](SensorBase.md) that outputs data about another [BasePart](BasePart.md) based on
[Humanoid](Humanoid.md) floor and ladder detection logic. It is primarily used for
sending data to a character controller. Using a [ControllerPartSensor](ControllerPartSensor.md)
allows you to detect [BaseParts](BasePart.md) in the same manner as the
[Humanoid](Humanoid.md) uses for detecting floors and ladders.


**Inherits:** [ControllerSensor](ControllerSensor.md)

**Memory Category:** Instances

## Properties

### ControllerPartSensor.HitFrame

The position in world space where the sensor hit the
[ControllerPartSensor.SensedPart](ControllerPartSensor.md).


The position in world space where the sensor hit the
[ControllerPartSensor.SensedPart](ControllerPartSensor.md).


**Type:** CFrame

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Output

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

**Simulationaccess:** true

### ControllerPartSensor.HitNormal

The surface normal at the position where the sensor hit the
[ControllerPartSensor.SensedPart](ControllerPartSensor.md).


The surface normal at the position where the sensor hit the SensedPart.


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Output

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

**Simulationaccess:** true

### ControllerPartSensor.LadderSearchHeight

The upper bound, in studs, of the vertical region the sensor searches for
a ladder when [ControllerPartSensor.SensorMode](ControllerPartSensor.md) is set to a ladder
mode.


Top of the vertical extent the sensor scans for a climbable ladder, in
studs relative to the sensor's parent [BasePart](BasePart.md). Together with
[ControllerPartSensor.LadderSearchOffset](ControllerPartSensor.md), it defines the height
range: the region extends upward to `LadderSearchHeight` minus
`LadderSearchOffset`.

Defaults to `6`; clamped to non-negative values.

Only affects sensing when [ControllerPartSensor.SensorMode](ControllerPartSensor.md) is a
ladder mode such as [SensorMode.Ladder](../enums/SensorMode.md). Because `SensorMode`
defaults to [SensorMode.Floor](../enums/SensorMode.md), this has no effect until `SensorMode`
is changed.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Input

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

**Simulationaccess:** true

### ControllerPartSensor.LadderSearchOffset

The downward offset, in studs, that positions the vertical region the
sensor searches for a ladder when [ControllerPartSensor.SensorMode](ControllerPartSensor.md)
is set to a ladder mode.


Downward offset, in studs relative to the parent [BasePart](BasePart.md), that
positions the vertical extent scanned for a climbable ladder. Behaves like
a hip-height offset: increasing it lowers both the bottom and top of the
searched region, and scales the rung-spacing tolerance used to decide
whether a surface is climbable.

Defaults to `5`; clamped to non-negative values.

Only affects sensing when [ControllerPartSensor.SensorMode](ControllerPartSensor.md) is a
ladder mode such as [SensorMode.Ladder](../enums/SensorMode.md). Because `SensorMode`
defaults to [SensorMode.Floor](../enums/SensorMode.md), this has no effect until `SensorMode`
is changed.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Input

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

**Simulationaccess:** true

### ControllerPartSensor.SearchDistance

The distance from the sensor's parent [BasePart](BasePart.md) to use when sensing
other parts.


The distance from the sensor's parent [BasePart](BasePart.md) to use when sensing
other parts.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Input

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

**Simulationaccess:** true

### ControllerPartSensor.SensedMaterial

The surface [Material](../enums/Material.md) of the [ControllerPartSensor.SensedPart](ControllerPartSensor.md)
that the sensor is currently detecting.


Surface [Material](../enums/Material.md) of the part the sensor currently detects, matching
the material [Humanoid](Humanoid.md) floor and ladder detection report for the
same contact. Updated as an output alongside
[ControllerPartSensor.SensedPart](ControllerPartSensor.md),
[ControllerPartSensor.HitFrame](ControllerPartSensor.md), and
[ControllerPartSensor.HitNormal](ControllerPartSensor.md) each time the sensor senses.

Defaults to [Material.Air](../enums/Material.md).


**Type:** Material

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

**Simulationaccess:** true

### ControllerPartSensor.SensedPart

A reference to the [BasePart](BasePart.md) hit by the sensor.


A reference to the [BasePart](BasePart.md) hit by the sensor.


**Type:** BasePart

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Output

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

**Simulationaccess:** true

### ControllerPartSensor.SensorMode

Determines what behavior this [SensorBase](SensorBase.md) uses when sensing other
parts.


Determines what behavior this [SensorBase](SensorBase.md) uses when sensing other
parts.

A setting of [SensorMode.Ladder](../enums/SensorMode.md) performs the same ladder detection
logic used by a [Humanoid](Humanoid.md) to populate sensor output. It currently
always senses along the forward vector of its parent [BasePart](BasePart.md).

A setting of [SensorMode.Floor](../enums/SensorMode.md) performs the same floor detection
logic used by a [Humanoid](Humanoid.md) to populate sensor output. It currently
always senses along the negative up vector of the world.


**Type:** SensorMode

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Input

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

**Simulationaccess:** true

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#controllerpartsensor) — 5 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
