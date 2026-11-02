---
title: WhisperChatPrivacyMode — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/WhisperChatPrivacyMode.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/WhisperChatPrivacyMode.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# WhisperChatPrivacyMode

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/WhisperChatPrivacyMode.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Describes which other players a player allows to initiate a whisper (direct)
chat with them in an experience.


Describes which other players a player allows to initiate a whisper (direct)
chat with them in an experience. A whisper chat is only permitted when
**both** the sender and the recipient have
[WhisperChatPrivacyMode.AllUsers](WhisperChatPrivacyMode.md); if either player's mode is
[WhisperChatPrivacyMode.NoOne](WhisperChatPrivacyMode.md), the private chat is blocked. The setting
comes from the player's account privacy configuration and is applied when the
[Player](../classes/Player.md) object is created. Defaults to
[WhisperChatPrivacyMode.NoOne](WhisperChatPrivacyMode.md).


## Items

### AllUsers

The player allows any other player in the experience to initiate a whisper
chat with them.


**Value:** 0

### NoOne

The player does not allow any other player to initiate a whisper chat with
them.


**Value:** 1

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
