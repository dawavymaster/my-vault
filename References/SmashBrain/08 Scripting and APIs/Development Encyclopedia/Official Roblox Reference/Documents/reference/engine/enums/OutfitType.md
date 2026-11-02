---
title: OutfitType — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/OutfitType.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/OutfitType.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# OutfitType

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/OutfitType.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Categorizes a saved player outfit by its content type, used to filter or
specify outfit type in [AvatarEditorService](../classes/AvatarEditorService.md) methods.


`OutfitType` is an enum used with [AvatarEditorService](../classes/AvatarEditorService.md) to distinguish
saved player outfits by their content. It is accepted by
[AvatarEditorService:GetOutfitsAsync()](../classes/AvatarEditorService.md) and
[AvatarEditorService:GetOutfits()](../classes/AvatarEditorService.md) as a filter.

The most common values are [OutfitType.Avatar](OutfitType.md) (a full-body outfit) and
[OutfitType.Makeup](OutfitType.md) (a makeup-only configuration). Passing
[OutfitType.All](OutfitType.md) to a query method returns outfits of every type with no
filtering applied.


## Items

### All

Returns outfits of every type, with no filtering applied.


**Value:** 1

### Avatar

A full-body avatar outfit.


**Value:** 2

### DynamicHead

An outfit containing a dynamic head.


**Value:** 3

### Shoes

An outfit consisting of a pair of shoes.


**Value:** 4

### Makeup

An outfit consisting of makeup items applied to the avatar's face.


**Value:** 5

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
