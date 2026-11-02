---
title: AlphaMode — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/AlphaMode.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AlphaMode.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# AlphaMode

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AlphaMode.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Used by [SurfaceAppearance.AlphaMode](../classes/SurfaceAppearance.md) to determine how the alpha channel
of the [SurfaceAppearance.ColorMap](../classes/SurfaceAppearance.md) of a [SurfaceAppearance](../classes/SurfaceAppearance.md) is
used.


Used by [SurfaceAppearance.AlphaMode](../classes/SurfaceAppearance.md) to determine how the alpha channel
of the [SurfaceAppearance.ColorMap](../classes/SurfaceAppearance.md) of a [SurfaceAppearance](../classes/SurfaceAppearance.md) is
used.


## Items

### Overlay

Overlays the [ColorMap](../classes/SurfaceAppearance.md) on top of the
underlying part color based on the map's alpha channel.


**Value:** 0

### Transparency

Uses the [ColorMap](../classes/SurfaceAppearance.md) alpha channel to
control the transparency of the surface.


**Value:** 1

### TintMask

Uses the [ColorMap](../classes/SurfaceAppearance.md) alpha channel to
control the amount of [SurfaceAppearance.Color](../classes/SurfaceAppearance.md) tinting.


**Value:** 2

### Opaque

Ignores the [ColorMap](../classes/SurfaceAppearance.md) alpha channel and
assumes an opacity value of 1 everywhere.


**Value:** 3

**Tags:** ["NotBrowsable"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
