---
title: DistortionSoundEffect — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/DistortionSoundEffect.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DistortionSoundEffect.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# DistortionSoundEffect

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DistortionSoundEffect.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Distorts audio, making it sound fuzzier and overdriven.


A distortion effect is used to simulate the effect that would occur when
overdriving older style audio equipment (such as vacuum tubes). This effect
causes clipping in the sound and adds a general "fuzziness".

Like all other [SoundEffect](SoundEffect.md), a DistortionSoundEffect can be applied
either to a [Sound](Sound.md) or [SoundGroup](SoundGroup.md) by being parented to either.


**Inherits:** [SoundEffect](SoundEffect.md)

**Memory Category:** Instances

## Properties

### DistortionSoundEffect.Level

The intensity of the effect.


Range: 0 to 1 (default 0.5) The intensity of the effect. Setting this
property to its minimum (0) will cause no distortion at all.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["LegacySound"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20D-F.md#distortionsoundeffect) — 1 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
