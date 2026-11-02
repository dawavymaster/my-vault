---
title: Pages — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/Pages.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Pages.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Pages

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Pages.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

An abstract class for pages objects.


An object which is essentially a table of pages, each of which is a sorted
list of the key/value pairs.


**Inherits:** [Instance](Instance.md)

**Descendants:** [AudioPages](AudioPages.md), [BanHistoryPages](BanHistoryPages.md), [CapturesPages](CapturesPages.md), [CatalogPages](CatalogPages.md), [DataStoreKeyPages](DataStoreKeyPages.md), [DataStoreListingPages](DataStoreListingPages.md), [DataStorePages](DataStorePages.md), [DataStoreVersionPages](DataStoreVersionPages.md), [FriendPages](FriendPages.md), [InventoryPages](InventoryPages.md), [MemoryStoreHashMapPages](MemoryStoreHashMapPages.md), [OutfitPages](OutfitPages.md), [StandardPages](StandardPages.md), [RecommendationPages](RecommendationPages.md)

**Tags:** ["NotCreatable", "NotReplicated"]

**Memory Category:** Instances

**Code Samples:** ["pages-iterator"]

## Properties

### Pages.IsFinished

Whether or not the current page is the last page available.


Whether or not the current page is the last page available.


**Type:** boolean

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

## Methods

### Pages:AdvanceToNextPageAsync

Iterates to the next page in the pages object, if possible.


Iterates to the next page in the pages object, if possible. The request
limit is the same of the endpoint originally called.


**Returns**

- result (`()`): 

**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

### Pages:GetCurrentPage

Returns the items on the current page. The keys in the item are determined
by the source of this object.


Returns the items on the current page. The keys in the item are determined
by the source of this object.


**Returns**

- result (`Array`): An array of entries on the current page, where the keys in each entry
are determined by the service that originally provided this Pages
object.


**Security:** None

**Thread Safety:** Unsafe

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20N-P.md#pages) — 2 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
