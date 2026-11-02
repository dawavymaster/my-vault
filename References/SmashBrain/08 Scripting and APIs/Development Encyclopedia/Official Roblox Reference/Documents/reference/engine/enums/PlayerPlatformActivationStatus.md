---
title: PlayerPlatformActivationStatus — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/PlayerPlatformActivationStatus.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/PlayerPlatformActivationStatus.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# PlayerPlatformActivationStatus

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/PlayerPlatformActivationStatus.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Describes whether a player is new, active, lapsed, or reactivated on Roblox.


The `PlayerPlatformActivationStatus` enum describes a player's platform-wide
activity status on Roblox, based on the last 60 days.


## Items

### Unknown

Segment data is unavailable.


**Value:** 0

### New

The player signed up for Roblox within the last 60 days.


**Value:** 1

### Active

The player played on Roblox in the last 60 days and is not `New` or
`Reactivated`.


**Value:** 2

### Lapsed

The player has not played on Roblox in the last 60 days.


**Value:** 3

### Reactivated

The player returned to Roblox within the last 60 days after being
`Lapsed`.


**Value:** 4

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
