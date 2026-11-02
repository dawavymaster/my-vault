---
title: DataStoreInfo — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/DataStoreInfo.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DataStoreInfo.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# DataStoreInfo

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DataStoreInfo.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Object describing data store information.


Object describing data store information such as name, created time, and time
last updated. This object is a member of the [DataStoreListingPages](DataStoreListingPages.md)
object returned by [DataStoreService:ListDataStoresAsync()](DataStoreService.md).

See also:

- [Data Stores](../../../cloud-services/data-stores/index.md), an in-depth
  guide on data structure, management, error handling, etc.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "NotReplicated"]

**Memory Category:** Instances

## Properties

### DataStoreInfo.CreatedTime

Indicates when the data store was created in milliseconds since epoch.


This property indicates when the data store was created in milliseconds
since epoch.


**Type:** int64

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": true}

**Capabilities:** ["DataStore"]

### DataStoreInfo.DataStoreName

The name of the data store.


This property indicates the name of the data store. It is used as a unique
identifier to retrieve a data store instance with
[DataStoreService:GetDataStore()](DataStoreService.md).


**Type:** string

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": true}

**Capabilities:** ["DataStore"]

### DataStoreInfo.UpdatedTime

Indicates the last time the data store was updated in milliseconds since
epoch.


This property indicates the last time the data store was updated in
milliseconds since epoch.


**Type:** int64

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": true}

**Capabilities:** ["DataStore"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20D-F.md#datastoreinfo) — 3 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
