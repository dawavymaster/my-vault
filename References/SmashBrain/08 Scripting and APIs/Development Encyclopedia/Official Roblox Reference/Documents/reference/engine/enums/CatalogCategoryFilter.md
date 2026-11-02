---
title: CatalogCategoryFilter — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/CatalogCategoryFilter.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/CatalogCategoryFilter.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# CatalogCategoryFilter

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/CatalogCategoryFilter.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Filters Avatar Shop catalog search results by a predefined category such as
Featured, Premium, or Recommended.


Used with [CatalogSearchParams.CategoryFilter](../datatypes/CatalogSearchParams.md) to narrow Avatar Shop
catalog search results by category when calling
[AvatarEditorService:SearchCatalogAsync()](../classes/AvatarEditorService.md). Defaults to
[CatalogCategoryFilter.None](CatalogCategoryFilter.md), which applies no category filter and
returns items from all categories.

To filter by collectible items (Limited and Limited Unique), use
[SalesTypeFilter.Collectibles](SalesTypeFilter.md) via
[CatalogSearchParams.SalesTypeFilter](../datatypes/CatalogSearchParams.md) instead of the deprecated
[CatalogCategoryFilter.Collectibles](CatalogCategoryFilter.md) value.


## Items

### None

No category filter is applied; returns items from all categories. This is
the default value of [CatalogSearchParams.CategoryFilter](../datatypes/CatalogSearchParams.md).


**Value:** 1

### Featured

Returns only items editorially featured in the Avatar Shop catalog.


**Value:** 2

### Collectibles

Deprecated. Previously filtered for collectible items; use
[SalesTypeFilter.Collectibles](SalesTypeFilter.md) via
[CatalogSearchParams.SalesTypeFilter](../datatypes/CatalogSearchParams.md) instead.


**Value:** 3

**Tags:** ["Deprecated"]

### CommunityCreations

Returns only items created by community developers.


**Value:** 4

### Premium

Returns only items available to Roblox Premium subscribers.


**Value:** 5

### Recommended

Returns only items recommended by the catalog for the current user.


**Value:** 6

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
