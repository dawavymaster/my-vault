---
title: ParticleFlipbookMode — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/ParticleFlipbookMode.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ParticleFlipbookMode.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ParticleFlipbookMode

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ParticleFlipbookMode.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Determines the type of the flipbook animation.


Determines the type of the flipbook animation.


## Items

### Loop

Continuously play through all frames, starting back at the first frame
after playing the last.


**Value:** 0

### OneShot

Play through the animation only once across the particle's lifetime. With
this setting, the [ParticleEmitter.FlipbookFramerate](../classes/ParticleEmitter.md) property
doesn't apply; instead, the framerate is determined by the particle's
[ParticleEmitter.Lifetime](../classes/ParticleEmitter.md) divided evenly by the number of frames in
the animation. **OneShot** animations are useful for clear non-repeating
animations, such as an explosion that creates a puff of smoke and then
fades out.


**Value:** 1

### PingPong

Play from the first to the last frame, then in reverse from the last to
the first, repeating throughout the [ParticleEmitter.Lifetime](../classes/ParticleEmitter.md) of
the particle.


**Value:** 2

### Random

Play the frames in a random order, blending/crossfading from one frame to
the next. This can be useful for organic particle textures at low
framerates, such as stars slowly twinkling between subtly different
shapes.


**Value:** 3

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
