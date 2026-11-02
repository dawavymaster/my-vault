---
title: AtmosphereSensor — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/AtmosphereSensor.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AtmosphereSensor.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# AtmosphereSensor

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AtmosphereSensor.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A [SensorBase](SensorBase.md) that outputs data about the
[AirDensity](AtmosphereSensor.md) and
[RelativeWindVelocity](AtmosphereSensor.md) at the
sensor's position.


A [SensorBase](SensorBase.md) that outputs data about the
[AirDensity](AtmosphereSensor.md) and
[RelativeWindVelocity](AtmosphereSensor.md) at the
sensor's position.


**Inherits:** [SensorBase](SensorBase.md)

**Memory Category:** Instances

## Properties

### AtmosphereSensor.AirDensity

Measures the density of the air where the sensor is positioned.


Measures the density of the air where the sensor is positioned.


**Type:** float

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Output

**Serialization:** {"can_load": false, "can_save": true}

**Capabilities:** ["Basic"]

**Simulationaccess:** true

### AtmosphereSensor.RelativeWindVelocity

Reports the wind velocity relative to the sensor.


Reports the wind velocity relative to the sensor.


**Type:** Vector3

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Output

**Serialization:** {"can_load": false, "can_save": true}

**Capabilities:** ["Basic"]

**Simulationaccess:** true

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)
