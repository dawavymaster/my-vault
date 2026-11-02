---
title: MembershipType — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/MembershipType.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/MembershipType.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# MembershipType

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/MembershipType.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

The membership type of a Player.


Describes the paid-membership tier associated with a [Player](../classes/Player.md). The value
is exposed via the [Player.MembershipType](../classes/Player.md) property, which defaults to
[MembershipType.None](MembershipType.md) and is set automatically by the server when the
player joins. Prefer [Player.HasRobloxSubscription](../classes/Player.md) to check for an
active paid subscription.

The legacy Builders Club tiers ([MembershipType.BuildersClub](MembershipType.md),
[MembershipType.TurboBuildersClub](MembershipType.md),
[MembershipType.OutrageousBuildersClub](https://create.roblox.com/docs/reference/engine/enums/MembershipType.md%29) are no longer available for
purchase and are retained only for backward compatibility. All active paid
memberships are represented by [MembershipType.Premium](MembershipType.md).


## Items

### None

The player does not have an active paid membership.


**Value:** 0

### BuildersClub

Legacy Builders Club membership. No longer available for purchase;
retained for compatibility. Active paid memberships use
[MembershipType.Premium](MembershipType.md).


**Value:** 1

### TurboBuildersClub

Legacy Turbo Builders Club membership. No longer available for purchase;
retained for compatibility. Active paid memberships use
[MembershipType.Premium](MembershipType.md).


**Value:** 2

### OutrageousBuildersClub

Legacy Outrageous Builders Club membership. No longer available for
purchase; retained for compatibility. Active paid memberships use
[MembershipType.Premium](MembershipType.md).


**Value:** 3

### Premium

The player has an active Premium membership.


**Value:** 4

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
