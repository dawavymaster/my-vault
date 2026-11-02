---
title: DataStoreGetOptions — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/DataStoreGetOptions.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DataStoreGetOptions.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# DataStoreGetOptions

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DataStoreGetOptions.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Specifies additional parameters for a [GlobalDataStore:GetAsync()](GlobalDataStore.md) call.


An object that specifies additional parameters for a
[GlobalDataStore:GetAsync()](GlobalDataStore.md) call.

See also:

- [Data Stores](../../../cloud-services/data-stores/index.md), an in-depth
  guide on data structure, management, error handling, etc.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotReplicated"]

**Memory Category:** Instances

## Properties

### DataStoreGetOptions.UseCache

Specifies whether [GlobalDataStore:GetAsync()](GlobalDataStore.md) can return a locally
cached value.


This property controls whether [GlobalDataStore:GetAsync()](GlobalDataStore.md) may
return a locally cached value instead of fetching from the data store
backend. It defaults to `true`.

When `true`, if a cached value for the key exists and has not expired,
[GlobalDataStore:GetAsync()](GlobalDataStore.md) returns that cached value immediately
without a backend request. When `false`, the cache is bypassed and the
call always retrieves the latest value from the data store backend.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["DataStore"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20D-F.md#datastoregetoptions) — 1 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
