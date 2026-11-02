---
title: EqualizerSoundEffect — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/EqualizerSoundEffect.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/EqualizerSoundEffect.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# EqualizerSoundEffect

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/EqualizerSoundEffect.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Controls the volume of incoming audio across three frequency ranges.


An equalizer allows for control of the volume of various frequency ranges for
the [Sound](Sound.md) or [SoundGroup](SoundGroup.md) the effect is parented to. This can be
used to highlight particular elements of audio or minimize or outright
eliminate others. The [EqualizerSoundEffect](EqualizerSoundEffect.md) gives control over three
ranges of frequency: Low, Mid, and High. Their specific frequencies are as
follows:

- Low: 0 - 400 Hz
- Mid: 400 - 4000 Hz
- High: 4000+ Hz


**Inherits:** [SoundEffect](SoundEffect.md)

**Memory Category:** Instances

## Properties

### EqualizerSoundEffect.HighGain

The output volume of frequencies greater than 4000 Hz.


Range: -80 to 10 (default 0) The output volume of frequencies greater than
4000 Hz. Measured in dB.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["LegacySound"]

### EqualizerSoundEffect.LowGain

The output volume of frequencies lower than 400 Hz.


Range: -80 to 10 (default 0) The output volume of frequencies lower than
400 Hz. Measured in dB.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["LegacySound"]

### EqualizerSoundEffect.MidGain

The output volume of frequencies between 400 and 4000 Hz.


Range: -80 to 10 (default 0) The output volume of frequencies between 400
and 4000 Hz. Measured in dB.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["LegacySound"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20D-F.md#equalizersoundeffect) — 3 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
