---
title: PitchShiftSoundEffect — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/PitchShiftSoundEffect.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PitchShiftSoundEffect.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# PitchShiftSoundEffect

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PitchShiftSoundEffect.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Adjusts the pitch of a sound without changing its playback speed.


The PitchShiftSoundEffect raises or lowers the pitch of the associated Sound
or SoundGroup without changing the playback speed of the audio. This effect
can be computationally expensive.


**Inherits:** [SoundEffect](SoundEffect.md)

**Memory Category:** Instances

## Properties

### PitchShiftSoundEffect.Octave

The percentage to shift the original pitch.


Range: 0.5 to 2 (default 1.25) The percentage to shift the original pitch.
Setting this to its minimum (0.5) lowers the octave by 1, setting this to
its maximum (2) increases the octave by 1.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["LegacySound"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20N-P.md#pitchshiftsoundeffect) — 1 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
