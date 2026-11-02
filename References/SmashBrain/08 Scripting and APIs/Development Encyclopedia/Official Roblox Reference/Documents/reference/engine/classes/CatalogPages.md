---
title: CatalogPages — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/CatalogPages.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/CatalogPages.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# CatalogPages

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/CatalogPages.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A special version of [Pages](Pages.md) that stores the results of an Avatar Editor
catalog search.


[CatalogPages](CatalogPages.md) is a special version of [Pages](Pages.md) returned by
[AvatarEditorService:SearchCatalogAsync()](AvatarEditorService.md) and
[AvatarEditorService:GetBundlesByAssetIdAsync()](AvatarEditorService.md). Each page is a list of
tables describing the catalog items that matched the query, such as each
item's ID, name, type, and price.

Iterate with the members inherited from [Pages](Pages.md):
[Pages:GetCurrentPage()](Pages.md), [Pages:AdvanceToNextPageAsync()](Pages.md), and
[Pages.IsFinished](Pages.md).


**Inherits:** [Pages](Pages.md)

**Tags:** ["NotCreatable", "NotReplicated"]

**Memory Category:** Instances

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)
