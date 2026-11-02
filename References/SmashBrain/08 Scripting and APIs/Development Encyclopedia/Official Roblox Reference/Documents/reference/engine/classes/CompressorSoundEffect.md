---
title: CompressorSoundEffect — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/CompressorSoundEffect.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/CompressorSoundEffect.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# CompressorSoundEffect

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/CompressorSoundEffect.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Adjusts the dynamic range of audio.


A [CompressorSoundEffect](CompressorSoundEffect.md) is used to reduce the dynamic range of audio
by moving the highs and lows of a signal closer together. It does this by
lowering the volume of the highest parts of a source while at the same time
raising the overall volume. This type of effect is useful when you have many
sounds playing and you want to make sure the quieter ones are still audible.
This effect can be applied to either an individual [Sound](Sound.md) or
[SoundGroup](SoundGroup.md) by parenting it to the desired instance.

A compressor has several properties which determine how it works. The
[Threshold](CompressorSoundEffect.md) is the audio level where the
compressor will start to lower the volume. As soon as the source goes below
the threshold, the compressor will stop lowering the volume.

The [Attack](CompressorSoundEffect.md) determines how long it takes
for the compressed effect to fully apply. After the threshold has been crossed
the compressor will lower the volume over time until the desired ratio has
been reached. It will take the time specified by
[Attack](CompressorSoundEffect.md) to reach this ratio.

The [Release](CompressorSoundEffect.md) determines how long it takes
for the compressor to remove its effect. After the volume of the source is
under the threshold, the compressor will restore the volume back to the
original over the time specified by
[Release](CompressorSoundEffect.md).

Along with lowering the volume when the sound has passed the threshold, a
compressor will also amplify the entire sound (after any threshold lowering
has taken effect). This allows quieter sounds to be amplified while louder
sounds can stay about the same. The
[GainMakeup](CompressorSoundEffect.md) determines how much the
effect amplifies the sound.


**Inherits:** [SoundEffect](SoundEffect.md)

**Memory Category:** Instances

## Properties

### CompressorSoundEffect.Attack

The time the effect takes to become active after its
[Threshold](CompressorSoundEffect.md) has been reached.


The time the effect takes to become active after its
[Threshold](CompressorSoundEffect.md) has been reached. Range
is `0.1` to `1` (default `0.1`), measured in seconds.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["LegacySound"]

### CompressorSoundEffect.GainMakeup

The overall amplification applied to the effect's [Sound](Sound.md) or
[SoundGroup](SoundGroup.md) after attenuation of sounds above the threshold.


The overall amplification applied to the effect's [Sound](Sound.md) or
[SoundGroup](SoundGroup.md) after attenuation of sounds above the threshold. Keep
in mind this amplification will occur as long as the effect is active,
regardless of whether the
[Threshold](CompressorSoundEffect.md) has been reached or not.
Range is `-30` to `30` (default `0`), measured in dB.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["LegacySound"]

### CompressorSoundEffect.Ratio

The ratio between the [SideChain](CompressorSoundEffect.md)
sound effect, and this sound effect.


The ratio between the [SideChain](CompressorSoundEffect.md)
sound effect, and this sound effect.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["LegacySound"]

### CompressorSoundEffect.Release

The time the effect takes to become inactive after its sound is below the
[Threshold](CompressorSoundEffect.md).


The time the effect takes to become inactive after its sound is below the
[Threshold](CompressorSoundEffect.md). Range is `0` to `5`
(default `0.1`), measured in seconds.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["LegacySound"]

### CompressorSoundEffect.SideChain

Applies a ducking effect to the compressor sound effect. The behavior of
the sidechain depends on the [Sound](Sound.md) or [SoundGroup](SoundGroup.md) linked to
it.


Applies a ducking effect to the compressor sound effect. The behavior of
the sidechain depends on the [Sound](Sound.md) or [SoundGroup](SoundGroup.md) linked to
it.


**Type:** Instance

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["LegacySound"]

### CompressorSoundEffect.Threshold

Volume level at which point the compressor applies its effect.


Volume level at which point the compressor applies its effect. If the
effect's [Sound](Sound.md) or [SoundGroup](SoundGroup.md) is below the effect will not
attenuate the sound, although the
[GainMakeup](CompressorSoundEffect.md) will still be applied.
Range is `-80` to `0` (default `0`), measured in dB.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["LegacySound"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#compressorsoundeffect) — 5 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
