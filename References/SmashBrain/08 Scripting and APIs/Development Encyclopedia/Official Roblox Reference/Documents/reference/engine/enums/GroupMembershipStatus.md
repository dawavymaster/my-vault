---
title: GroupMembershipStatus — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/GroupMembershipStatus.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/GroupMembershipStatus.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# GroupMembershipStatus

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/GroupMembershipStatus.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Defines the possible outcomes of the [GroupService:PromptJoinAsync()](../classes/GroupService.md)
method.


`GroupMembershipStatus` is an enumeration that represents the result of a
player's interaction with the [GroupService:PromptJoinAsync()](../classes/GroupService.md) method.
It conveys the player's group membership status after the prompt.


## Items

### None

The player chose not to join, cancelled the prompt, or was not eligible to
join the group.


**Value:** 0

### Joined

The player successfully joined the group during the prompt.


**Value:** 1

### JoinRequestPending

The player submitted a request to join the group, or already had a pending
join request prior to prompting.


**Value:** 2

### AlreadyMember

The player was already a member of the group.


**Value:** 3

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
