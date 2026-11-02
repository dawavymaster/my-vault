---
title: ParticleEmitterShapeStyle — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/ParticleEmitterShapeStyle.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ParticleEmitterShapeStyle.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ParticleEmitterShapeStyle

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ParticleEmitterShapeStyle.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Controls whether a [ParticleEmitter](../classes/ParticleEmitter.md) emits particles from the surface or
the volume of its shape.


Controls whether a [ParticleEmitter](../classes/ParticleEmitter.md) emits particles from the surface or
throughout the volume of the shape defined by [ParticleEmitter.Shape](../classes/ParticleEmitter.md).
Used with the [ParticleEmitter.ShapeStyle](../classes/ParticleEmitter.md) property, which defaults to
[ParticleEmitterShapeStyle.Volume](ParticleEmitterShapeStyle.md).


## Items

### Volume

Particles emit from throughout the interior volume of the emitter shape.


**Value:** 0

### Surface

Particles emit only from the outer surface of the emitter shape.


**Value:** 1

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
