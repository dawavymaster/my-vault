---
title: ReverbSoundEffect — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/ReverbSoundEffect.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ReverbSoundEffect.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ReverbSoundEffect

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ReverbSoundEffect.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Reverberates audio, simulating the effect of bouncing off walls in a room.


The **ReverbSoundEffect** simulates the effect of sounds bouncing off of
several surfaces (such as walls in a room), which causes several overlapping
echoes that arrive at the listener at slightly offset times.

Like all other [SoundEffects](SoundEffect.md), a [ReverbSoundEffect](ReverbSoundEffect.md)
can be applied either to a [Sound](Sound.md) or [SoundGroup](SoundGroup.md) by being
parented to either.


**Inherits:** [SoundEffect](SoundEffect.md)

**Memory Category:** Instances

## Properties

### ReverbSoundEffect.DecayTime

Sets how long it takes for the reverberating echoes to fade out
completely.


Range: 0.1 to 20 (default 1.5) Sets how long it takes for the
reverberating echoes to fade out completely. Larger decay times simulate
larger (empty) spaces


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["LegacySound"]

### ReverbSoundEffect.Density

Controls how many reflections are generated.


Range: 0 to 1 (default 1) Controls how many reflections are generated.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["LegacySound"]

### ReverbSoundEffect.Diffusion

Controls how smooth and reflective the simulated surfaces are.


Range: 0 to 1 (default 1) Controls how smooth and reflective the simulated
surfaces are. The lower this value, the more discrete the echoes are. At
higher levels the echos will blend more.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["LegacySound"]

### ReverbSoundEffect.DryLevel

The output volume of the original sound.


Range: -80 to 10 (default -6) The output volume of the original sound.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["LegacySound"]

### ReverbSoundEffect.WetLevel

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
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20Q-S.md#reverbsoundeffect) — 4 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
