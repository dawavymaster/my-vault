---
title: MuteState — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/MuteState.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/MuteState.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# MuteState

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/MuteState.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Describes whether a voice chat participant's microphone is actively
transmitting audio.


[MuteState](MuteState.md) is the microphone mute status of a local player in a voice
chat session. It is passed in [VoiceChatService](../classes/VoiceChatService.md) events such as
`VoiceChatPlayerMuteStateChangedClientToServer` and
`VoiceChatPlayerMuteStateChangedServerToClient`. Defaults to
[MuteState.Unmuted](MuteState.md).


## Items

### Unmuted

The participant's microphone is active and transmitting audio.


**Value:** 0

### Muted

The participant's microphone is muted and not transmitting audio.


**Value:** 1

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
