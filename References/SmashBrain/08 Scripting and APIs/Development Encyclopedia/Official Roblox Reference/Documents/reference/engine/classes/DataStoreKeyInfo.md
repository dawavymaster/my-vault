---
title: DataStoreKeyInfo — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/DataStoreKeyInfo.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DataStoreKeyInfo.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# DataStoreKeyInfo

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DataStoreKeyInfo.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

An object specifying information about a particular version of the key.


An object describing information about a particular version of the key. This
is returned as the second return value by [GlobalDataStore:GetAsync()](GlobalDataStore.md),
[GlobalDataStore:UpdateAsync()](GlobalDataStore.md),
[GlobalDataStore:IncrementAsync()](GlobalDataStore.md),
[GlobalDataStore:RemoveAsync()](GlobalDataStore.md), and
[DataStore:GetVersionAsync()](DataStore.md).

See also:

- [Data Stores](../../../cloud-services/data-stores/index.md), an in-depth
  guide on data structure, management, error handling, etc.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "NotReplicated"]

**Memory Category:** Instances

## Properties

### DataStoreKeyInfo.CreatedTime

The date and time the object was created.


This property indicates the date and time the object was created,
formatted as the number of milliseconds since epoch.


**Type:** int64

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": true}

**Capabilities:** ["DataStore"]

### DataStoreKeyInfo.UpdatedTime

The date and time the object was last updated.


This property indicates the date and time the object was last updated,
formatted as the number of milliseconds since epoch.


**Type:** int64

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": true}

**Capabilities:** ["DataStore"]

### DataStoreKeyInfo.Version

Uniquely identifies the version of the object.


This property uniquely identifies the version of the object. It can be
passed to [DataStore:GetVersionAsync()](DataStore.md) or
[DataStore:RemoveVersionAsync()](DataStore.md) to get or remove the version
respectively.


**Type:** string

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": true}

**Capabilities:** ["DataStore"]

## Methods

### DataStoreKeyInfo:GetMetadata

Returns the metadata associated with the object.


This function returns the metadata associated with the latest version of
the object.


**Returns**

- result (`Dictionary`): Metadata associated with the key.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["DataStore"]

### DataStoreKeyInfo:GetUserIds

An array of [UserIds](Player.md) tagged with a key.


This function returns an array of [UserIds](Player.md) tagged
with the object.


**Returns**

- result (`Array`): An array of [UserIds](Player.md) associated with the object.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["DataStore"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20D-F.md#datastorekeyinfo) — 5 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
