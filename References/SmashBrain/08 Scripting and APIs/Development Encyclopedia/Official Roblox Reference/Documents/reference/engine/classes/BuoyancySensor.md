---
title: BuoyancySensor — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/BuoyancySensor.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BuoyancySensor.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# BuoyancySensor

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BuoyancySensor.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A [SensorBase](SensorBase.md) that outputs data about how its [BasePart](BasePart.md) is
interacting with [Terrain](Terrain.md) water.


A [SensorBase](SensorBase.md) that outputs data about how its [BasePart](BasePart.md) is
interacting with [Terrain](Terrain.md) water, allowing you to determine if the part
is or is not in water.


**Inherits:** [SensorBase](SensorBase.md)

**Memory Category:** Instances

## Properties

### BuoyancySensor.FullySubmerged

True when the entirety of the [BasePart](BasePart.md) is submerged in
[Terrain](Terrain.md) water with at least one voxel of water above it.


This property is true when the entirety of the [BasePart](BasePart.md) is
submerged in [Terrain](Terrain.md) water with at least one voxel of water above
it.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Output

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

**Simulationaccess:** true

### BuoyancySensor.TouchingSurface

True when any position on the [BasePart](BasePart.md) is touching [Terrain](Terrain.md)
water.


This property is true when any position on the [BasePart](BasePart.md) is
touching [Terrain](Terrain.md) water. The detection measurements are not exact
and may use the bounding box of the part instead of its exact geometry.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Output

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

**Simulationaccess:** true

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#buoyancysensor) — 2 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
