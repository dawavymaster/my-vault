---
title: ColorGradingEffect — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/ColorGradingEffect.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ColorGradingEffect.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ColorGradingEffect

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ColorGradingEffect.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Modifies how color values calculated by the renderer should be converted to
the screen's color range.


The **ColorGradingEffect** effect modifies how color values calculated by the
renderer should be converted to the screen's color range, impacting the mood
and appearance of your place.

**ColorGradingEffect** is expected to be parented to [Lighting](Lighting.md) and will
be ignored if parented elsewhere. Multiple instances cannot be combined and
only the most recently parented instance to [Lighting](Lighting.md) will be applied.

For more details on this effect and others, see
[Post-Processing Effects](../../../environment/post-processing-effects.md).


**Inherits:** [PostEffect](PostEffect.md)

**Memory Category:** Instances

## Properties

### ColorGradingEffect.TonemapperPreset

Specifies which tone mapper preset to use.


Specifies which [TonemapperPreset](../enums/TonemapperPreset.md) to use.
[TonemapperPreset.Retro](../enums/TonemapperPreset.md) is meant to imitate the look of the pre‑2019
Roblox lighting system.


**Type:** TonemapperPreset

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Environment"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#colorgradingeffect) — 1 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
