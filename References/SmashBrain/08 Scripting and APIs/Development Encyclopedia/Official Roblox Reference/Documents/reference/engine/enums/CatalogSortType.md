---
title: CatalogSortType — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/CatalogSortType.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/CatalogSortType.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# CatalogSortType

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/CatalogSortType.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Specifies the sort order for catalog search results returned by
[AvatarEditorService:SearchCatalogAsync()](../classes/AvatarEditorService.md).


[CatalogSortType](CatalogSortType.md) specifies how catalog search results are ordered when
using [AvatarEditorService:SearchCatalogAsync()](../classes/AvatarEditorService.md). Set this on a
[CatalogSearchParams](../datatypes/CatalogSearchParams.md) object via its `SortType` property, which
defaults to [CatalogSortType.Relevance](CatalogSortType.md).

For [CatalogSortType.Bestselling](CatalogSortType.md) and
[CatalogSortType.MostFavorited](CatalogSortType.md), the time window used to aggregate the
sort metric is controlled by [CatalogSearchParams.SortAggregation](../datatypes/CatalogSearchParams.md).


## Items

### Relevance

Sorts catalog results by relevance to the search keyword or other query
parameters.


**Value:** 1

### PriceHighToLow

Sorts catalog results from the highest price to the lowest price.


**Value:** 2

### PriceLowToHigh

Sorts catalog results from the lowest price to the highest price.


**Value:** 3

### MostFavorited

Sorts catalog results by the number of times items have been favorited,
with most-favorited items listed first.


**Value:** 5

### RecentlyCreated

Sorts catalog results by creation date, with the most recently created
items listed first.


**Value:** 6

### Bestselling

Sorts catalog results by total sales, with best-selling items listed
first.


**Value:** 7

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
