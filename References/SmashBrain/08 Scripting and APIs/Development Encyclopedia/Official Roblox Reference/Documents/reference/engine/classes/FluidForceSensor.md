---
title: FluidForceSensor — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/FluidForceSensor.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/FluidForceSensor.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# FluidForceSensor

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/FluidForceSensor.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A [SensorBase](SensorBase.md) that outputs [Force](FluidForceSensor.md),
[Torque](FluidForceSensor.md) and
[CenterOfPressure](FluidForceSensor.md).


`FluidForceSensor` is a [SensorBase](SensorBase.md) which outputs the results of fluid
force simulation from the last physics frame for the part it is attached to.
The sensor outputs the [Force](FluidForceSensor.md),
[Torque](FluidForceSensor.md) and
[CenterOfPressure](FluidForceSensor.md) which were computed
by the fluid force simulation on the last physics frame.


**Inherits:** [SensorBase](SensorBase.md)

**Memory Category:** Instances

## Properties

### FluidForceSensor.CenterOfPressure

Assembly center of pressure offset from its center of mass in world
coordinates.


Assembly center of pressure offset from its center of mass in world
coordinates.


**Type:** Vector3

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Output

**Serialization:** {"can_load": false, "can_save": true}

**Capabilities:** ["Basic"]

**Simulationaccess:** true

### FluidForceSensor.Force

Assembly fluid force in world coordinates.


Assembly fluid force in world coordinates.


**Type:** Vector3

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Output

**Serialization:** {"can_load": false, "can_save": true}

**Capabilities:** ["Basic"]

**Simulationaccess:** true

### FluidForceSensor.Torque

Assembly fluid torque in world coordinates.


Assembly fluid torque in world coordinates.


**Type:** Vector3

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Output

**Serialization:** {"can_load": false, "can_save": true}

**Capabilities:** ["Basic"]

**Simulationaccess:** true

## Methods

### FluidForceSensor:EvaluateAsync

Asynchronously computes force, torque, and center of pressure for the
parent part of a sensor given provided inputs.


Asynchronously computes force, torque, and center of pressure for the
parent part of a sensor given provided inputs.


**Parameters**

- linearVelocity (`Vector3`): Linear velocity in world coordinates.


- angularVelocity (`Vector3`): Angular velocity in world coordinates.


- cframe (`CFrame`): [CFrame](../datatypes/CFrame.md) to be used for evaluation.


**Returns**

- result (`Tuple`): Tuple of [Force](FluidForceSensor.md),
[Torque](FluidForceSensor.md) and
[CenterOfPressure](FluidForceSensor.md) calculated
given the input parameters.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

**Simulationaccess:** true

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)
