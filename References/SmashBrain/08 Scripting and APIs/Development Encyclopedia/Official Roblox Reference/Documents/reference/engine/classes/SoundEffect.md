---
title: SoundEffect — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/SoundEffect.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SoundEffect.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# SoundEffect

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SoundEffect.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

SoundEffect is the base class that all other sound effects derive from. A
SoundEffect can be applied to either a [Sound](Sound.md) or [SoundGroup](SoundGroup.md) by
being parented to either.


SoundEffect is the base class that all other sound effects derive from. A
SoundEffect can be applied to either a [Sound](Sound.md) or [SoundGroup](SoundGroup.md) by
being parented to either. Multiple effects can be applied to the same Sound or
SoundGroup. The order the effects will be applied in is determined by that
effect's Priority.


**Inherits:** [Instance](Instance.md)

**Descendants:** [ChorusSoundEffect](ChorusSoundEffect.md), [CompressorSoundEffect](CompressorSoundEffect.md), [DistortionSoundEffect](DistortionSoundEffect.md), [EchoSoundEffect](EchoSoundEffect.md), [EqualizerSoundEffect](EqualizerSoundEffect.md), [FlangeSoundEffect](FlangeSoundEffect.md), [PitchShiftSoundEffect](PitchShiftSoundEffect.md), [ReverbSoundEffect](ReverbSoundEffect.md), [TremoloSoundEffect](TremoloSoundEffect.md)

**Tags:** ["NotCreatable"]

**Memory Category:** Instances

## Properties

### SoundEffect.Enabled

Toggles the effect on and off.


Toggles the effect on and off. True by default.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["LegacySound"]

### SoundEffect.Priority

Determines the order the effect will be applied in relation to other
effects.


Determines the order the effect will be applied in relation to other
effects. Higher priority effects will be applied earlier. The exception is
when Priority equals 0 (which is the default). In this case, the base
priority for the effect will be used. If the priority of two effects are
equal, then the order is undetermined.


**Type:** int

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["LegacySound"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20Q-S.md#soundeffect) — 1 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
