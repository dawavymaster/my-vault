---
title: DataStoreIncrementOptions — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/DataStoreIncrementOptions.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DataStoreIncrementOptions.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# DataStoreIncrementOptions

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DataStoreIncrementOptions.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Specifies additional parameters for a [GlobalDataStore:IncrementAsync()](GlobalDataStore.md)
call.


An object that specifies additional parameters for a
[GlobalDataStore:IncrementAsync()](GlobalDataStore.md) call.

See also:

- [Data Stores](../../../cloud-services/data-stores/index.md), an in-depth
  guide on data structure, management, error handling, etc.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotReplicated"]

**Memory Category:** Instances

## Methods

### DataStoreIncrementOptions:GetMetadata

Gets the custom metadata set with this [DataStoreIncrementOptions](DataStoreIncrementOptions.md)
instance.


This function gets custom metadata associated with this
[DataStoreIncrementOptions](DataStoreIncrementOptions.md) instance.


**Returns**

- result (`Dictionary`): Metadata associated with this [DataStoreIncrementOptions](DataStoreIncrementOptions.md)
instance.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["DataStore"]

### DataStoreIncrementOptions:SetMetadata

Sets custom metadata to be associated with the key.


This function sets custom metadata used by
[GlobalDataStore:IncrementAsync()](GlobalDataStore.md) to associate metadata with a key.
Metadata should be in key-value pair form.


**Parameters**

- attributes (`Dictionary`): Metadata values to set for the key.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["DataStore"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20D-F.md#datastoreincrementoptions) — 2 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
