---
title: ParticleFlipbookTextureCompatible — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/ParticleFlipbookTextureCompatible.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ParticleFlipbookTextureCompatible.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ParticleFlipbookTextureCompatible

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ParticleFlipbookTextureCompatible.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Indicates whether a [ParticleEmitter](../classes/ParticleEmitter.md)'s flipbook texture dimensions are
compatible with the selected flipbook layout.


Describes runtime compatibility between a [ParticleEmitter](../classes/ParticleEmitter.md)'s texture
and its [FlipbookLayout](../classes/ParticleEmitter.md). Flipbook
playback requires a 1024×1024 texture; if the texture does not meet this
requirement, the engine sets
[ParticleFlipbookTextureCompatible.NotCompatible](ParticleFlipbookTextureCompatible.md) and disables flipbook
playback. The value begins as [ParticleFlipbookTextureCompatible.Unknown](ParticleFlipbookTextureCompatible.md)
and transitions to [ParticleFlipbookTextureCompatible.Compatible](ParticleFlipbookTextureCompatible.md) or
[ParticleFlipbookTextureCompatible.NotCompatible](ParticleFlipbookTextureCompatible.md) once texture dimensions
are resolved. Set automatically by the engine; not writable from scripts.


## Items

### NotCompatible

The [ParticleEmitter](../classes/ParticleEmitter.md)'s flipbook texture dimensions are incompatible
with the active flipbook layout (the texture must be 1024×1024); flipbook
playback is suppressed.


**Value:** 0

### Compatible

The [ParticleEmitter](../classes/ParticleEmitter.md)'s flipbook texture dimensions are confirmed
compatible with the active flipbook layout; flipbook playback proceeds
normally.


**Value:** 1

### Unknown

Compatibility has not yet been determined; this is the initial state
before the engine resolves the flipbook texture dimensions.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
