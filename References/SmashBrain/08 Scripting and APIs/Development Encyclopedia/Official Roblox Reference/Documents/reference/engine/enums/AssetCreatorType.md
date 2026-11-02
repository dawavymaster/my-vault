---
title: AssetCreatorType — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/AssetCreatorType.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AssetCreatorType.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# AssetCreatorType

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AssetCreatorType.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Indicates whether an asset is owned by an individual user or a group.


Indicates whether an asset is owned by an individual user or a group. Used as
the `CreatorType` field in the request parameters of
[AssetService:CreateAssetAsync()](../classes/AssetService.md) and
[AssetService:CreateAssetVersionAsync()](../classes/AssetService.md) to specify the type of entity
that will own the resulting asset. When set to [AssetCreatorType.User](AssetCreatorType.md),
the accompanying `CreatorId` is interpreted as a user ID; when set to
[AssetCreatorType.Group](AssetCreatorType.md), it is interpreted as a group ID.


## Items

### User

The asset is owned by an individual user; the accompanying creator ID is a
user ID.


**Value:** 0

### Group

The asset is owned by a group; the accompanying creator ID is a group ID.


**Value:** 1

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
