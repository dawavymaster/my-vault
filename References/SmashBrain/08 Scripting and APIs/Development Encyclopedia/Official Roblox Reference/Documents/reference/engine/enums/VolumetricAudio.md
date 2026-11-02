---
title: VolumetricAudio — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/VolumetricAudio.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/VolumetricAudio.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# VolumetricAudio

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/VolumetricAudio.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Controls how the engine renders volumetric audio effects.


Controls how the engine renders volumetric audio effects, allowing sound to
emanate from the surface of a [Part](../classes/Part.md) rather than a single point in
space.


## Items

### Disabled

Volumetric audio is disabled; sound emanates from a single point.


**Value:** 0

### Automatic

Currently equivalent to [VolumetricAudio.Disabled](VolumetricAudio.md).


**Value:** 1

### Enabled

Volumetric audio is enabled; sound emanates from the object's volume.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
