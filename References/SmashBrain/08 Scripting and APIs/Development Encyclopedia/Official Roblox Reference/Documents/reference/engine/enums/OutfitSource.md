---
title: OutfitSource — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/OutfitSource.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/OutfitSource.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# OutfitSource

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/OutfitSource.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Filters which outfits are returned by
[AvatarEditorService:GetOutfitsAsync()](../classes/AvatarEditorService.md) based on how they were obtained.


Specifies whether [AvatarEditorService:GetOutfitsAsync()](../classes/AvatarEditorService.md) should return
all of a user's outfits, only outfits the user created themselves, or only
outfits the user purchased. Pass this value as the `outfitSource` parameter of
[AvatarEditorService:GetOutfitsAsync()](../classes/AvatarEditorService.md).


## Items

### All

Return all outfits regardless of whether they were created or purchased.


**Value:** 1

### Created

Return only outfits that the user created themselves (editable outfits).


**Value:** 2

### Purchased

Return only outfits that the user purchased (non-editable outfits).


**Value:** 3

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
