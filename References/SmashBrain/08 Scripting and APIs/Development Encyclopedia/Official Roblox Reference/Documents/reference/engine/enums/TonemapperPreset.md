---
title: TonemapperPreset — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/TonemapperPreset.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/TonemapperPreset.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# TonemapperPreset

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/TonemapperPreset.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Controls which tone-mapping algorithm [ColorGradingEffect](../classes/ColorGradingEffect.md) applies to
the rendered scene.


Controls which tone-mapping algorithm [ColorGradingEffect](../classes/ColorGradingEffect.md) applies to
the rendered scene. Assign one of these values to
[ColorGradingEffect.TonemapperPreset](../classes/ColorGradingEffect.md) to choose between the current
Roblox visual style and the legacy pre-2019 appearance.


## Items

### Default

Sets the tone mapper to use the post‑2019 Roblox appearance which provides
vivid colors and high contrasts.


**Value:** 0

### Retro

Sets the tone mapper to imitate the pre‑2019 Roblox appearance. Colors
look less saturated and there is less contrast between them.


**Value:** 1

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
