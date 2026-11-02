---
title: ParticleEmitterShapeInOut — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/ParticleEmitterShapeInOut.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ParticleEmitterShapeInOut.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ParticleEmitterShapeInOut

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ParticleEmitterShapeInOut.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Controls the direction particles travel when emitted from a shaped
[ParticleEmitter](../classes/ParticleEmitter.md).


Controls whether particles emitted from a [ParticleEmitter](../classes/ParticleEmitter.md) travel
outward from, inward toward, or in both directions relative to the emitter
shape surface. Used with the [ParticleEmitter.ShapeInOut](../classes/ParticleEmitter.md) property,
which defaults to [ParticleEmitterShapeInOut.Outward](ParticleEmitterShapeInOut.md).


## Items

### Outward

Particles emit directed outward away from the emitter shape surface.


**Value:** 0

### Inward

Particles emit directed inward toward the center of the emitter shape.


**Value:** 1

### InAndOut

Particles emit in both outward and inward directions from the emitter
shape surface, chosen randomly per particle.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
