---
title: TremoloSoundEffect — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/TremoloSoundEffect.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TremoloSoundEffect.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# TremoloSoundEffect

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TremoloSoundEffect.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Creates a trembling effect on a sound by varying the volume of the sound up
and down.


The TremoloSoundEffect creates a trembling effect on a sound by varying the
volume of the sound up and down.

Like all other [SoundEffects](SoundEffect.md), a TremoloSoundEffect can be
applied either to a [Sound](Sound.md) or [SoundGroup](SoundGroup.md) by being parented to
either.


**Inherits:** [SoundEffect](SoundEffect.md)

**Memory Category:** Instances

## Properties

### TremoloSoundEffect.Depth

Controls how much the volume will raise and lower.


Range: 0 to 1 (default 1) Controls how much the volume will raise and
lower. This value ranges between 0 (minimum volume) and 1 (maximum
volume). If set to its minimum, the volume will not oscillate at all.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["LegacySound"]

### TremoloSoundEffect.Duty

Controls how long during one volume oscillation the effect will be active.


Range: 0 to 1 (default 0.5) Controls how long during one volume
oscillation the effect will be active, specifically what percentage
between 0 (0%) and 1 (100%).


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["LegacySound"]

### TremoloSoundEffect.Frequency

Sets how often the effect will oscillate the volume.


Range: 0.1 to 20 (default 5) Sets how often the effect will oscillate the
volume. Measured in Hz.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["LegacySound"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20T-Z.md#tremolosoundeffect) — 3 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
