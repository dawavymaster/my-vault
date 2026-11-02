---
title: SensorMode — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/SensorMode.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/SensorMode.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# SensorMode

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/SensorMode.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Specifies whether a [ControllerPartSensor](../classes/ControllerPartSensor.md) targets floor or ladder
geometry, and which detection algorithm to use.


The [SensorMode](SensorMode.md) enum controls both the type of geometry a
[ControllerPartSensor](../classes/ControllerPartSensor.md) targets (floor surfaces or ladder rungs) and the
detection algorithm it applies. [SensorMode.Floor](SensorMode.md) and
[SensorMode.Ladder](SensorMode.md) use the current sensing algorithms, while
[SensorMode.ClassicFloor](SensorMode.md) and [SensorMode.ClassicLadder](SensorMode.md) preserve
legacy behavior. The default value of [ControllerPartSensor.SensorMode](../classes/ControllerPartSensor.md)
is [SensorMode.Floor](SensorMode.md).


## Items

### Floor

Detects floor surfaces below the part using the modern detection
algorithm; the default value of [ControllerPartSensor.SensorMode](../classes/ControllerPartSensor.md).


**Value:** 0

### Ladder

Detects ladder surfaces adjacent to the part using the modern
piercing-based detection algorithm.


**Value:** 1

### ClassicFloor

Detects floor surfaces below the part using the legacy raycast-based
algorithm.


**Value:** 2

### ClassicLadder

Detects ladder surfaces adjacent to the part using the legacy ladder
detection algorithm.


**Value:** 3

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
