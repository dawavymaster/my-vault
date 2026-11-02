---
title: AvatarChatServiceFeature — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/AvatarChatServiceFeature.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AvatarChatServiceFeature.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# AvatarChatServiceFeature

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AvatarChatServiceFeature.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A bitmask enum whose items represent individual avatar chat capabilities for
voice and video communication within an experience.


A bitmask enum whose items represent individual avatar chat capabilities for
voice and video communication within an experience. Each item is a single bit
flag; multiple flags are combined with bitwise-OR to form a feature mask that
`IsEnabled()` can test. Flags fall into three categories: universe/place
settings (set by the server based on creator configuration), user eligibility
and opt-in state (resolved per-player from backend permissions), and
moderation status.


## Items

### None

No avatar chat features are enabled. This is the default value of the
bitmask before any capabilities are resolved.


**Value:** 0

### UniverseAudio

Voice chat audio is enabled at the universe level. This is a server-side
setting configured by the experience creator; it must be combined with
[AvatarChatServiceFeature.PlaceAudio](AvatarChatServiceFeature.md) for audio to be active in a
given place.


**Value:** 1

### UniverseVideo

Avatar video (camera-based facial animation) is enabled at the universe
level. This is a server-side setting configured by the experience creator;
it must be combined with [AvatarChatServiceFeature.PlaceVideo](AvatarChatServiceFeature.md) for
video to be active in a given place.


**Value:** 2

### PlaceAudio

Voice chat audio is enabled for the current place. Both this flag and
[AvatarChatServiceFeature.UniverseAudio](AvatarChatServiceFeature.md) must be set for audio to be
active in the place.


**Value:** 4

### PlaceVideo

Avatar video (camera-based facial animation) is enabled for the current
place. Both this flag and [AvatarChatServiceFeature.UniverseVideo](AvatarChatServiceFeature.md)
must be set for video to be active in the place.


**Value:** 8

### UserAudioEligible

The user meets the requirements to use voice chat audio (age-verified, not
banned, etc.). Eligibility is resolved per-player from backend
permissions; it does not imply the user has opted in (see
[AvatarChatServiceFeature.UserAudio](https://create.roblox.com/docs/reference/engine/enums/AvatarChatServiceFeature.md%29).


**Value:** 16

### UserAudio

The user has opted in to voice chat audio. This flag is only meaningful
when [AvatarChatServiceFeature.UserAudioEligible](AvatarChatServiceFeature.md) is also set;
together they indicate the user both can and has chosen to use voice.


**Value:** 32

### UserVideoEligible

The user meets the requirements to use avatar video (camera-based facial
animation). Eligibility is resolved per-player from backend permissions;
it does not imply the user has opted in (see
[AvatarChatServiceFeature.UserVideo](https://create.roblox.com/docs/reference/engine/enums/AvatarChatServiceFeature.md%29).


**Value:** 64

### UserVideo

The user has opted in to avatar video (camera-based facial animation).
This flag is only meaningful when
[AvatarChatServiceFeature.UserVideoEligible](AvatarChatServiceFeature.md) is also set; together
they indicate the user both can and has chosen to use video.


**Value:** 128

### UserBanned

The user is currently banned from avatar chat features. When this flag is
present in the client features mask, voice and video capabilities are
unavailable to the player regardless of other eligibility flags.


**Value:** 256

### UserVerifiedForVoice

The user has completed voice verification.


**Value:** 512

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
