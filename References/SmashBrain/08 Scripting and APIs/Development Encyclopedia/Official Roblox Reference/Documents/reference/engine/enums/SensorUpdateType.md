---
title: SensorUpdateType — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/SensorUpdateType.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/SensorUpdateType.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# SensorUpdateType

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/SensorUpdateType.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Controls when a sensor recalculates its output properties.


Controls when a sensor recalculates its output properties. Assign this enum to
the `UpdateType` property on any [SensorBase](../classes/SensorBase.md)‑derived instance
([ControllerSensor](../classes/ControllerSensor.md), [FluidForceSensor](../classes/FluidForceSensor.md), [AtmosphereSensor](https://create.roblox.com/docs/reference/engine/classes/AtmosphereSensor.md%29)
to choose between automatic lazy evaluation and fully manual control.


## Items

### OnRead

The sensor lazily recalculates its output the next time an output property
is read and the output is marked dirty.


**Value:** 0

### Manual

The sensor never automatically recalculates its output; scripts are
responsible for driving output updates.


**Value:** 1

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
