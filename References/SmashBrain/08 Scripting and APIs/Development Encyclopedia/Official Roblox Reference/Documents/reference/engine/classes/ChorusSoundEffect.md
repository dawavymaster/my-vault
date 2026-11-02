---
title: ChorusSoundEffect — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/ChorusSoundEffect.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ChorusSoundEffect.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ChorusSoundEffect

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ChorusSoundEffect.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Makes audio more voluminous by simulating multiple voices playing the same
part.


A ChorusSoundEffect simulates the effect of multiple vocals or instruments
playing the same part. It does this by taking the original sound and
overlaying copies of that sound. These copies are not exact matches to the
original but instead vary in pitch slightly. This simulates a real chorus, as
different singers or instruments will have slight variations. This effect can
be applied to either an individual sound or to a sound group by parenting it
to the desired instance.

Like all other [SoundEffect](SoundEffect.md), a ChorusSoundEffect can be applied either
to a [Sound](Sound.md) or [SoundGroup](SoundGroup.md) by being parented to either.


**Inherits:** [SoundEffect](SoundEffect.md)

**Memory Category:** Instances

## Properties

### ChorusSoundEffect.Depth

Controls how intense the effect is.


Range: 0 to 1 (default 0.15) Controls how intense the effect is.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["LegacySound"]

### ChorusSoundEffect.Mix

Percentage of the original sound that will be applied to the filter.


Range: 0 to 1 (default 0.5) Percentage of the original sound that will be
applied to the filter. Raising this value will make the effect sound
louder and be more apparent.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["LegacySound"]

### ChorusSoundEffect.Rate

How frequently the pitch variation changes.


Range: 0 to 20 (default 0.5) How frequently the pitch variation changes.
Measured in Hz.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["LegacySound"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#chorussoundeffect) — 2 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
