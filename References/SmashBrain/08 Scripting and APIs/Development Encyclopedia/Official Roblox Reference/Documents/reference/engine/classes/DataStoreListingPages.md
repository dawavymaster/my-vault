---
title: DataStoreListingPages — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/DataStoreListingPages.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DataStoreListingPages.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# DataStoreListingPages

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DataStoreListingPages.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A special type of [Pages](Pages.md) object whose pages contain
[DataStoreInfo](DataStoreInfo.md) instances.


A special type of [Pages](Pages.md) object whose pages contain
[DataStoreInfo](DataStoreInfo.md) instances. [Pages:GetCurrentPage()](Pages.md) can be used to
retrieve an array of the [DataStoreInfo](DataStoreInfo.md) instances.

See also:

- [Data Stores](../../../cloud-services/data-stores/index.md), an in-depth
  guide on data structure, management, error handling, etc.


**Inherits:** [Pages](Pages.md)

**Tags:** ["NotCreatable", "NotReplicated"]

**Memory Category:** Instances

## Properties

### DataStoreListingPages.Cursor

Marks the position from which the next page of data stores is retrieved.


A read-only pagination cursor that marks the position from which the next
page of data stores is retrieved. Defaults to an empty string.

When you call [Pages:AdvanceToNextPageAsync()](Pages.md), a non-empty cursor
is sent as the exclusive start key so the request returns the data stores
that follow the current page; while it remains empty, the request fetches
the first page. The cursor is cleared once there are no more data stores
to return, at which point [Pages.IsFinished](Pages.md) becomes `true`.


**Type:** string

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": true}

**Capabilities:** ["DataStore"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20D-F.md#datastorelistingpages) — 1 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
