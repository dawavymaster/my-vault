---
title: SortDirection — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/SortDirection.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/SortDirection.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# SortDirection

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/SortDirection.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Controls whether results are ordered from lowest to highest or from highest to
lowest.


Controls the ordering direction of results returned by APIs that support
sorted retrieval, such as [DataStore:ListVersionsAsync()](../classes/DataStore.md) and
[MemoryStoreSortedMap:GetRangeAsync()](../classes/MemoryStoreSortedMap.md). Pass
[SortDirection.Ascending](SortDirection.md) to receive items ordered from lowest to highest
(or oldest to newest), and [SortDirection.Descending](SortDirection.md) to receive them
from highest to lowest (or newest to oldest).


## Items

### Ascending

Orders results from lowest to highest value, or from oldest to newest
entry.


**Value:** 0

### Descending

Orders results from highest to lowest value, or from newest to oldest
entry.


**Value:** 1

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
