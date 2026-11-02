---
title: ParticleFlipbookLayout — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/ParticleFlipbookLayout.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ParticleFlipbookLayout.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ParticleFlipbookLayout

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ParticleFlipbookLayout.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Determines the layout of the flipbook texture.


Determines the layout of the flipbook texture.


## Items

### None

Disable flipbook features and use the texture as a single static texture
over the particle's lifetime.


**Value:** 0

### Grid2x2

2&times;2 frames for a 4-frame animation.


**Value:** 1

### Grid4x4

4&times;4 frames for a 16-frame animation.


**Value:** 2

### Grid8x8

8&times;8 frames for a 64-frame animation.


**Value:** 3

### Custom

A custom grid size defined by
[FlipbookSizeX](../classes/ParticleEmitter.md) and
[FlipbookSizeY](../classes/ParticleEmitter.md).


**Value:** 4

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
