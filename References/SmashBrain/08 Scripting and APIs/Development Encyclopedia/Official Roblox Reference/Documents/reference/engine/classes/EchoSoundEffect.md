---
title: EchoSoundEffect — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/EchoSoundEffect.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/EchoSoundEffect.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# EchoSoundEffect

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/EchoSoundEffect.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Adds delayed repetitions of a sound with diminishing volume.


An echo effect causes a sound to repeat on a delay with diminishing volume,
simulating the real effect of an echo. This effect can be applied to either an
individual sound or to a sound group by parenting it to the desired instance.

The effect is controlled by several properties. First, the Delay is how long
the effect will wait to play the echoed sound. Feedback determines how much
the original signal is diminished to play as the echoed sound. Note that this
echoed sound also goes through the echo effect which will wait another delay
and play another echo. This process will repeat until the volume of the echoed
sound is negligible.

You can also adjust the wet/dry mix of the effect. The dry component of the
sound is the original sound that the effect is being applied to. You can
adjust the volume of the dry sound by adjusting the DryLevel. The wet sound is
the echoed effect itself, and its volume can be adjusted with WetLevel.

It is recommended to only use the EchoSoundEffect with sound groups. If an
echo effect is applied to a regular Sound, once that sound stops playing the
echo effect will also be cut off. When applied to a SoundGroup, the echo
effect will continue playing even if the original source sound has
stopped.Like all other [SoundEffect](SoundEffect.md), a EchoSoundEffect can be applied
either to a [Sound](Sound.md) or [SoundGroup](SoundGroup.md) by being parented to either.


**Inherits:** [SoundEffect](SoundEffect.md)

**Memory Category:** Instances

## Properties

### EchoSoundEffect.Delay

The amount of time between echoes.


Range: 0.01 to 5 (default 1) The amount of time between echoes. Measured
in seconds.

If a EchoSoundEffect is applied to a singular sound instead of a sound
group, if the sound stops playing before the delay causes an echo, the
echo will not play. Because of this, it is recommended to apply echo
effects to SoundGroups and not Sounds.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["LegacySound"]

### EchoSoundEffect.DryLevel

The output volume of the original sound.


Range: -80 to 10 (default 0) The output volume of the original sound.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["LegacySound"]

### EchoSoundEffect.Feedback

The echo decay every time the echo plays.


Range: 0 to 1 (default 0.5) The echo decay every time the echo plays.
Setting this at it's minimum (0) will cause no feedback, meaning the echo
won't be audible at all. Setting this at the maximum (1) will have no
decay, meaning the echoed sound will play at the level of the original and
will not diminish over time.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["LegacySound"]

### EchoSoundEffect.WetLevel

The output volume of the echoed effect.


Range: -80 to 10 (default 0) The output volume of the echoed effect.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["LegacySound"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20D-F.md#echosoundeffect) — 4 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
