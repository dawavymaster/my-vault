---
title: DataStoreKey — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/DataStoreKey.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DataStoreKey.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# DataStoreKey

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DataStoreKey.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Object representing a key on a [DataStoreKeyPages](DataStoreKeyPages.md) object.


Object representing a key on a [DataStoreKeyPages](DataStoreKeyPages.md) object. It contains
the key name as [DataStoreKey.KeyName](DataStoreKey.md). This object is a member of the
[DataStoreKeyPages](DataStoreKeyPages.md) object returned by
[DataStore:ListKeysAsync()](DataStore.md).

See also:

- [Data Stores](../../../cloud-services/data-stores/index.md), an in-depth
  guide on data structure, management, error handling, etc.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "NotReplicated"]

**Memory Category:** Instances

## Properties

### DataStoreKey.KeyName

The name of the key.


This property indicates the name of the key. This name can then be used in
other operations such as [GlobalDataStore:GetAsync()](GlobalDataStore.md) and
[GlobalDataStore:SetAsync()](GlobalDataStore.md).

If [DataStoreOptions.AllScopes](DataStoreOptions.md) was set to true when accessing the
data store through [DataStoreService:GetDataStore()](DataStoreService.md), the name will
include its scope as a prefix.


**Type:** string

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": true}

**Capabilities:** ["DataStore"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20D-F.md#datastorekey) — 1 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
