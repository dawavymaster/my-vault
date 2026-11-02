---
title: DataStorePages — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/DataStorePages.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DataStorePages.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# DataStorePages

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DataStorePages.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A [Pages](Pages.md) object that allows iteration through [OrderedDataStore](OrderedDataStore.md)
key/value pairs.


A special type of [Pages](Pages.md) object whose pages contain key/value pairs
from an [OrderedDataStore](OrderedDataStore.md). For this object,
[GetCurrentPage()](Pages.md) returns an array of tables,
each containing keys named **key** and **value**; these reflect the key/value
pair data.


**Inherits:** [Pages](Pages.md)

**Tags:** ["NotCreatable", "NotReplicated"]

**Memory Category:** Instances

**Code Samples:** ["OrderedDataStore-Basics"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)
