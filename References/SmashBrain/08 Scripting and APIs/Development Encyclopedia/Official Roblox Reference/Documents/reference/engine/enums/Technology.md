---
title: Technology — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/Technology.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/Technology.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Technology

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/Technology.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Enum used by [Lighting.Technology](../classes/Lighting.md) to represent the different lighting
systems available for rendering the 3D world.


This enum represents the different lighting systems available for rendering
the 3D world. It is used by the [Lighting.Technology](../classes/Lighting.md) property.

Note that [Lighting.Technology](../classes/Lighting.md) has been superseded by
[LightingStyle](../classes/Lighting.md) which determines the artistic
intent behind lighting, and
[PrioritizeLightingQuality](../classes/Lighting.md) which
indicates whether you prefer lighting/shading quality or view distance to
scale down first.


## Items

### Legacy

**Value:** 0

**Tags:** ["Deprecated"]

**Deprecation Message:** This option is deprecated and cannot be selected in Studio.


### Voxel

Uses a 4&times;4&times;4 voxel map for light and shadow calculation.


**Value:** 1

### Compatibility

Simulates the removed legacy technology and is now deprecated. To achieve
a similar look, use `Voxel` Lighting and add a [ColorGradingEffect](../classes/ColorGradingEffect.md)
post‑processing effect set to the [Retro](TonemapperPreset.md) preset.


**Value:** 2

**Deprecation Message:** This option is deprecated and cannot be selected in Studio.


### ShadowMap

Features shadow mapping that produces more realistic and crisp shadows
from sunlight or directional light sources.


**Value:** 3

### Future

Features the most advanced technology for high-fidelity lighting and
shadows.


**Value:** 4

### Unified

**Value:** 5

**Tags:** ["Deprecated"]

**Deprecation Message:** This option is deprecated and cannot be selected in Studio.

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
