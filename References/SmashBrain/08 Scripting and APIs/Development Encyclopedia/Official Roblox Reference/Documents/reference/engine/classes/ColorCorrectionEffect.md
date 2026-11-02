---
title: ColorCorrectionEffect — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/ColorCorrectionEffect.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ColorCorrectionEffect.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ColorCorrectionEffect

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ColorCorrectionEffect.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Adjusts color-related properties of the rendered world like saturation, tint,
brightness, and contrast.


[ColorCorrectionEffect](ColorCorrectionEffect.md) can be used to adjust several color-related
properties at once, including
[Saturation](ColorCorrectionEffect.md),
[TintColor](ColorCorrectionEffect.md),
[Brightness](ColorCorrectionEffect.md) and
[Contrast](ColorCorrectionEffect.md). It's useful for fine-tuning
the visual aesthetic of a world or communicating status effects to the player.
Multiple [ColorCorrectionEffect](ColorCorrectionEffect.md) objects can be applied at the same time
and they will compose their effects together.

Like other
[post-processing effects](../../../environment/post-processing-effects.md),
[ColorCorrectionEffect](ColorCorrectionEffect.md) will only work while
[Enabled](PostEffect.md) and when parented to [Lighting](Lighting.md) or
[Workspace.CurrentCamera](Workspace.md). Also, it may render differently depending on
your Studio settings (see **Editor&nbsp;Quality&nbsp;Level** in
**Rendering**).


**Inherits:** [PostEffect](PostEffect.md)

**Memory Category:** Instances

## Properties

### ColorCorrectionEffect.Brightness

Determines by how much the brightness of pixel colors will be shifted.


This property determines by how much the colors of pixels will be shifted.
A value of `-1` will cause all pixels to be completely black while a value
of `1` will cause them to be white.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Environment"]

### ColorCorrectionEffect.Contrast

Determines the change in separation between the dark and light colors.


This property determines the separation between the dark and light colors.
Values less than `0` have reduced contrast while values greater than `0`
have increased contrast.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Environment"]

### ColorCorrectionEffect.Saturation

Determines the change in intensity of colors.


This property determines the change in intensity of pixel colors. Values
above `1` will cause colors to be more vivid while values below `0` will
make colors more dull, eventually reaching full desaturation at `-1`.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Environment"]

### ColorCorrectionEffect.TintColor

Determines by how much the RGB channels of pixels are scaled.


This property determines by what factors the RGB channels of pixel colors
are scaled. The effect is multiplicative, so changing this to 
`[255, 0, 0]`
 (red) would cause the green and blue
channels to be multiplied by `0`.


**Type:** Color3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Environment"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#colorcorrectioneffect) — 4 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
