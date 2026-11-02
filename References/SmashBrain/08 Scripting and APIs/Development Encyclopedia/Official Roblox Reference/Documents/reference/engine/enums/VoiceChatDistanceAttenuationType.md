---
title: VoiceChatDistanceAttenuationType — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/VoiceChatDistanceAttenuationType.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/VoiceChatDistanceAttenuationType.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# VoiceChatDistanceAttenuationType

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/VoiceChatDistanceAttenuationType.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Enum used for preset distance attenuation curve options in the default voice
chat setup.


Each value in this enum represents a distance attenuation curve that can be
used by [VoiceChatService](../classes/VoiceChatService.md) when creating the default voice chat setup
using [AudioDeviceInput](../classes/AudioDeviceInput.md) and [AudioEmitter](../classes/AudioEmitter.md) objects.


## Items

### Inverse

Represents a distance attenuation curve that follows the inverse-squared
law. This is identical to the default distance attenuation of an
[AudioEmitter](../classes/AudioEmitter.md) instance.


**Value:** 0

### Legacy

Represents a linear-squared distance attenuation curve with a minimum
distance of `7` and a maximum distance of `80`. This is identical to the
distance attenuation used in the internal-only default voice setup that
does not use [AudioDeviceInput](../classes/AudioDeviceInput.md) and [AudioEmitter](../classes/AudioEmitter.md) objects.


**Value:** 1

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
