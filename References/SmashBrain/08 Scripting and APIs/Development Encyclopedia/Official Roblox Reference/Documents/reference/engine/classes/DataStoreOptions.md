---
title: DataStoreOptions — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/DataStoreOptions.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DataStoreOptions.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# DataStoreOptions

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DataStoreOptions.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Object used to provide additional parameters to
[DataStoreService:GetDataStore()](DataStoreService.md).


A configuration object passed as the third argument to
[DataStoreService:GetDataStore()](DataStoreService.md) to customize how the returned
[DataStore](DataStore.md) behaves. Create one with `Instance.new("DataStoreOptions")`,
set its properties, then pass it to `GetDataStore`. Currently the only
behavioral property is [DataStoreOptions.AllScopes](DataStoreOptions.md).


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotReplicated"]

**Memory Category:** Instances

## Properties

### DataStoreOptions.AllScopes

Whether the [GlobalDataStore](GlobalDataStore.md) should work with all scopes.


When set to `true`, the [DataStore](DataStore.md) returned by
[DataStoreService:GetDataStore()](DataStoreService.md) operates across all scopes instead
of a single scope. The `scope` parameter (second argument) to
`GetDataStore` must be an empty string (`""`) when this property is
enabled; passing a non-empty scope throws an error.

In all-scopes mode, every key is prefixed with its scope and a slash
separator. For example, [DataStore:ListKeysAsync()](DataStore.md) returns keys
such as `global/player_data_1234` or `houses/house3`. When you create or
access a key, you must include the scope prefix in the format
`scope/keyname`; omitting the slash throws an error.

Default value is `false`.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["DataStore"]

## Methods

### DataStoreOptions:SetExperimentalFeatures

Currently has no observable effect on data store behavior.


Accepts a dictionary of feature-name keys mapped to boolean values and
stores them on this [DataStoreOptions](DataStoreOptions.md) instance. Calling this method
has no observable effect on runtime behavior.


**Parameters**

- experimentalFeatures (`Dictionary`): Luau table in `key = value` format where the key is the experimental
feature name and the value is a boolean which specifies whether to
enable.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["DataStore"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20D-F.md#datastoreoptions) — 2 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
