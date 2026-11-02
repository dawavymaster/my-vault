---
title: SalesTypeFilter — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/SalesTypeFilter.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/SalesTypeFilter.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# SalesTypeFilter

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/SalesTypeFilter.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Filters catalog search results by sales type.


The [SalesTypeFilter](SalesTypeFilter.md) enum is used with
[CatalogSearchParams.SalesTypeFilter](../datatypes/CatalogSearchParams.md) to filter catalog search
results by their sales type when calling
[AvatarEditorService:SearchCatalogAsync()](../classes/AvatarEditorService.md).


## Items

### All

Returns all items regardless of sales type.


**Value:** 1

### Collectibles

Returns only collectible items (Limited and Limited Unique).


**Value:** 2

### Premium

Returns only items with Premium pricing.


**Value:** 3

### TimedOptions

Returns only items that have timed options available.


**Value:** 4

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
