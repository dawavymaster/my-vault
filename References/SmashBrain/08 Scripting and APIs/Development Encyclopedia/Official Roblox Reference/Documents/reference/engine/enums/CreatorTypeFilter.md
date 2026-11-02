---
title: CreatorTypeFilter — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/CreatorTypeFilter.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/CreatorTypeFilter.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# CreatorTypeFilter

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/CreatorTypeFilter.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Specifies which creator type to include when filtering catalog search results
in [CatalogSearchParams](../datatypes/CatalogSearchParams.md).


Specifies which creator type to include when filtering catalog search results.
Used with the [CatalogSearchParams.CreatorType](../datatypes/CatalogSearchParams.md) property to narrow
results to items made by individual users, groups, or any creator. The default
value of [CatalogSearchParams.CreatorType](../datatypes/CatalogSearchParams.md) is
[CreatorTypeFilter.All](CreatorTypeFilter.md).


## Items

### User

Limits catalog search results to items created by individual users.


**Value:** 0

### Group

Limits catalog search results to items created by groups.


**Value:** 1

### All

Includes items from all creator types; no filtering by creator is applied.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
