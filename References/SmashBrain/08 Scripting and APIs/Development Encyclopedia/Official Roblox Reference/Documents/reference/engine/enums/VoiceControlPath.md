---
title: VoiceControlPath — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/VoiceControlPath.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/VoiceControlPath.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# VoiceControlPath

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/VoiceControlPath.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Identifies which leg of a voice chat control-plane operation is being
reported.


Identifies which voice control-plane path triggered a [VoiceChatService](../classes/VoiceChatService.md)
event such as `RelayCandidatesGathered` or `VoiceSetupFailed`:
[VoiceControlPath.Join](VoiceControlPath.md) (enter a voice room),
[VoiceControlPath.Publish](VoiceControlPath.md) (send local microphone audio), or
[VoiceControlPath.Subscribe](VoiceControlPath.md) (receive remote audio).


## Items

### Publish

Represents the outbound audio path, through which a client sends local
microphone audio to the room.


**Value:** 0

### Subscribe

Represents the inbound audio path, through which a client receives remote
participants' audio streams.


**Value:** 1

### Join

Represents the room-join path, through which a client establishes
membership in a voice room.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
