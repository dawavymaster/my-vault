---
title: TextureMode — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/TextureMode.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/TextureMode.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# TextureMode

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/TextureMode.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Describes how the texture of a [Trail](../classes/Trail.md) or [Beam](../classes/Beam.md) behaves.


Describes how the texture of a [Trail](../classes/Trail.md) or [Beam](../classes/Beam.md) behaves.


## Items

### Stretch

For a [Trail](../classes/Trail.md), the texture will stretch out based on the lifetime of
the trail, and shrink inwards if the trail's attachments stop moving.

For a [Beam](../classes/Beam.md), the texture will repeat
[TextureLength](../classes/Beam.md) times across the beam's overall
length. See [here](../../../effects/beams.md#texture-lengthmode) for
details.


**Value:** 0

### Wrap

For a [Trail](../classes/Trail.md), the texture will be tiled as the length of the trail
changes, but the textures will remain stationary relative to their
attachments.

For a [Beam](../classes/Beam.md), the texture repetitions will equal the beam's overall
length (in&nbsp;studs) divided by its
[TextureLength](../classes/Beam.md). See
[here](../../../effects/beams.md#texture-lengthmode) for details.


**Value:** 1

### Static

For a [Trail](../classes/Trail.md), the texture will be rolled out as the attachments
move, and they will remain in place until their lifetime is met. This
setting is ideal for trail textures that should appear "stamped" where
rendered, such as paw prints or tire tracks.

This value is not supported for [Beam](../classes/Beam.md) and therefore behaves
identically to **Wrap**.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
