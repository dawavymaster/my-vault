---
title: CatalogSortAggregation — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/CatalogSortAggregation.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/CatalogSortAggregation.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# CatalogSortAggregation

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/CatalogSortAggregation.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Specifies the time window over which catalog items are aggregated when sorting
[CatalogSearchParams](../datatypes/CatalogSearchParams.md) results.


Specifies the time window used to aggregate catalog item data when sorting
search results via [CatalogSearchParams.SortAggregation](../datatypes/CatalogSearchParams.md). The
selected period determines which sales, popularity, or relevance signals are
counted toward the sort order. [CatalogSortAggregation.AllTime](CatalogSortAggregation.md) is the
default.


## Items

### Past12Hours

Aggregates catalog data from the past 12 hours when sorting search
results.


**Value:** 1

### PastDay

Aggregates catalog data from the past day when sorting search results.


**Value:** 2

### Past3Days

Aggregates catalog data from the past 3 days when sorting search results.


**Value:** 3

### PastWeek

Aggregates catalog data from the past week when sorting search results.


**Value:** 4

### PastMonth

Aggregates catalog data from the past month when sorting search results.


**Value:** 5

### AllTime

Aggregates catalog data across all time when sorting search results.


**Value:** 6

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
