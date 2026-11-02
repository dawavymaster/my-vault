---
title: ChatRestrictionStatus — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/ChatRestrictionStatus.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ChatRestrictionStatus.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ChatRestrictionStatus

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ChatRestrictionStatus.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Describes the chat restriction status that a third-party platform reports for
a user.


The `ChatRestrictionStatus` enum represents whether a user is permitted to
participate in text or voice chat as determined by a third-party platform such
as Xbox or PlayStation. Platform-level restrictions reflect parental controls,
age restrictions, or account-level communication settings that the platform
enforces independently of Roblox. This status is surfaced through properties
such as [Player.ThirdPartyTextChatRestrictionStatus](../classes/Player.md),
`FriendCommunicationRestrictionStatus`, and `VoiceChatRestrictionStatus`, all
of which default to [ChatRestrictionStatus.Unknown](ChatRestrictionStatus.md) until the platform
reports a definitive value.


## Items

### Unknown

The platform's chat restriction status for the user has not yet been
determined; this is the default value for all ChatRestrictionStatus
properties.


**Value:** 0

### NotRestricted

The third-party platform has confirmed the user has no chat restrictions
in effect.


**Value:** 1

### Restricted

The third-party platform has reported the user is restricted from chat,
typically due to parental controls or platform communication settings.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
