---
title: BloomEffect — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/BloomEffect.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BloomEffect.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# BloomEffect

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BloomEffect.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Simulates the camera viewing a very bright light.


The **BloomEffect** simulates the camera viewing a very bright light. It
causes brighter colors to glow, similar to applying the neon
[Material](BasePart.md) to everything, including the [Sky](Sky.md).
Multiple **BloomEffect** objects can be applied at once and they will compose
their effects together.

Like other post-processing effects, **BloomEffect** will only work while
[Enabled](PostEffect.md) and when parented to [Lighting](Lighting.md) or
[Workspace.CurrentCamera](Workspace.md). Also, it may render differently depending on
your Studio settings (see the **Quality Level** settings in **Rendering**
&rarr; **Performance**).

For more details on this effect and others, see
[Post-Processing Effects](../../../environment/post-processing-effects.md).


**Inherits:** [PostEffect](PostEffect.md)

**Memory Category:** Instances

## Properties

### BloomEffect.Intensity

Determines the additive blending intensity.


Intensity determines how intensely the colors that bloom (determined by
the [Threshold](https://create.roblox.com/docs/reference/engine/classes/BloomEffect.md%29) will additively blend with
themselves. Higher values will produce brighter colors.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Environment"]

### BloomEffect.Size

Determines the radius of the bloom in pixels.


Size determines the radius of the bloom effect in pixels in a similar
manner to [BlurEffect.Size](BlurEffect.md). Larger values create a wider bloom
effect, and a value of 0 will disable the bleed (but not the color
adjustment).


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Environment"]

### BloomEffect.Threshold

Determines how bright a color must be before it blooms.


Threshold determines how bright a color can be before it blooms. If set to
1, only pure white colors will bloom. If set to 0, all colors will bloom.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Environment"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#bloomeffect) — 3 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
