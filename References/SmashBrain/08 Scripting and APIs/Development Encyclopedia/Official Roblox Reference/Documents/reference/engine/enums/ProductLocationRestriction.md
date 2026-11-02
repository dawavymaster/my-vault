---
title: ProductLocationRestriction — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/ProductLocationRestriction.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ProductLocationRestriction.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ProductLocationRestriction

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ProductLocationRestriction.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Specifies the purchase locations permitted for an avatar item.


Specifies the purchase locations permitted for an avatar item, as returned in
the `AllowedSaleLocations` field of the product info table from
[MarketplaceService:GetProductInfo()](../classes/MarketplaceService.md). The item creator sets the
restriction on the Marketplace; it controls whether the item can be sold
in-experience and in which experiences. See [ProductLocationRestriction](ProductLocationRestriction.md)
items for each restriction.


## Items

### AvatarShop

Item is purchasable only in the Marketplace.


**Value:** 0

### AllowedGames

Item is purchasable in the Marketplace and experiences owned by the item
creator.


**Value:** 1

### AllGames

(Default) Item is purchasable in the Marketplace and all experiences.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
