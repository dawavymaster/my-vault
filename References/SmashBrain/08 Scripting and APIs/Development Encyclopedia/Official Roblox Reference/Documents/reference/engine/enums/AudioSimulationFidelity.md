---
title: AudioSimulationFidelity — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/AudioSimulationFidelity.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AudioSimulationFidelity.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# AudioSimulationFidelity

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AudioSimulationFidelity.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Enum which determines how detailed audio simulation should be for
[AudioEmitters](../classes/AudioEmitter.md) and [AudioListeners](../classes/AudioListener.md).


This enum, used with [AudioEmitter.SimulationFidelity](../classes/AudioEmitter.md) and
[AudioListener.SimulationFidelity](../classes/AudioListener.md), determines how detailed audio
simulation should be.


## Items

### None

No acoustic simulation occurs; only direction and distance are taken into
account.


**Value:** 0

### Automatic

The audio engine simulates transmission, diffraction, and reflections at a
level of detail suitable to most devices.


**Value:** 1

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
