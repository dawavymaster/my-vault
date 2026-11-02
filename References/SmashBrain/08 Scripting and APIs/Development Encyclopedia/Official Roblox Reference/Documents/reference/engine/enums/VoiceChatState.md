---
title: VoiceChatState — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/VoiceChatState.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/VoiceChatState.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# VoiceChatState

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/VoiceChatState.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Describes the connection state of a local player's voice chat session.


Describes the connection state of a local player's voice chat session. The
session progresses through the [VoiceChatState](VoiceChatState.md) items from idle, through
joining, to joined, and then to leaving, ended, or failed when the session
concludes.


## Items

### Idle

The player is not connected to voice chat and no join attempt is in
progress.


**Value:** 0

### Joining

A voice chat join attempt is in progress for the first time.


**Value:** 1

### JoiningRetry

A voice chat join is being retried after a previous attempt did not
succeed.


**Value:** 2

### Joined

The player has successfully joined the voice chat session and is actively
connected.


**Value:** 3

### Leaving

The player is in the process of disconnecting from the voice chat session.


**Value:** 4

### Ended

The voice chat session has ended normally.


**Value:** 5

### Failed

The voice chat session ended due to an error, such as a failure to join or
a mid-session error.


**Value:** 6

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
