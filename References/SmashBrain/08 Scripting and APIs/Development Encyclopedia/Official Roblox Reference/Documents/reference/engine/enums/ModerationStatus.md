---
title: ModerationStatus — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/ModerationStatus.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ModerationStatus.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ModerationStatus

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ModerationStatus.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Indicates the moderation review state of an avatar outfit or asset.


The `ModerationStatus` enum represents the current moderation review state of
avatar content such as outfits and assets. It is returned by
[AvatarCreationService](../classes/AvatarCreationService.md) moderation events —
[AvatarCreationService.AvatarModerationCompleted](../classes/AvatarCreationService.md),
[AvatarCreationService.AvatarAssetModerationCompleted](../classes/AvatarCreationService.md), and
[AvatarCreationService.AvatarOutfitModerationCompleted](../classes/AvatarCreationService.md) — to communicate
the outcome of a moderation check.


## Items

### ReviewedApproved

The content completed moderation review and was approved for use.


**Value:** 1

### ReviewedRejected

The content completed moderation review and was rejected.


**Value:** 2

### NotReviewed

The content has been submitted but moderation review is still pending.


**Value:** 3

### NotApplicable

Moderation review is not applicable to this content.


**Value:** 4

### Invalid

An unrecognized or error moderation status returned when the server
response cannot be mapped to a known value.


**Value:** 5

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
