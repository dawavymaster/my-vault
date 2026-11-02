---
title: RsvpStatus — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/RsvpStatus.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/RsvpStatus.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# RsvpStatus

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/RsvpStatus.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Indicates a player's RSVP response to a Roblox experience event.


Indicates a player's RSVP response to a Roblox experience event.
[SocialService:GetEventRsvpStatusAsync()](../classes/SocialService.md) returns a value of this enum
to reflect whether a player has responded to an event invitation, and
`PromptRsvpToEventCompleted` passes both the new and previous status as
`RsvpStatus` values when a player finishes interacting with the RSVP prompt.


## Items

### None

The player has not yet responded to the event invitation; this is the
default RSVP state.


**Value:** 0

### Going

The player has accepted the event invitation and confirmed they are going.


**Value:** 1

### NotGoing

The player has declined the event invitation and indicated they are not
going.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
