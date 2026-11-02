---
title: MemoryStoreService — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/MemoryStoreService.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/MemoryStoreService.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# MemoryStoreService

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/MemoryStoreService.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Exposes methods to access specific primitives within MemoryStore.


A top-level singleton class which exposes methods to access specific
primitives within the MemoryStoreService. Use it for any data that rapidly
changes that other servers can restore, such as global leaderboards,
matchmaking queues, and auction houses.

For a more in-depth look, see
[Memory Stores](../../../cloud-services/memory-stores/index.md). For the
limits and quotas of the service, see
[Limits and Quotas](../../../cloud-services/memory-stores/index.md#limits-and-quotas).


**Inherits:** [Instance](Instance.md)

**Tags:** ["Service"]

**Memory Category:** Instances

## Methods

### MemoryStoreService:GetHashMap

Returns a [MemoryStoreHashMap](MemoryStoreHashMap.md) instance for the provided name.


Returns a [MemoryStoreHashMap](MemoryStoreHashMap.md) instance for the provided name. The
name is global within the game, so any place that uses the same name
accesses the same hash map.


**Parameters**

- name (`string`): The name of the hash map.


**Returns**

- result (`MemoryStoreHashMap`): A [MemoryStoreHashMap](MemoryStoreHashMap.md) instance for the provided name.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["DataStore"]

### MemoryStoreService:GetQueue

Returns a [MemoryStoreQueue](MemoryStoreQueue.md) instance for the provided name.


Returns a [MemoryStoreQueue](MemoryStoreQueue.md) instance for the provided name. The
name is global within the game, thus any place that uses the same name
accesses the same queue.


**Parameters**

- name (`string`): Name of the queue.


- invisibilityTimeout (`int`): **(Optional)** Invisibility timeout, in seconds, for read operations
through this queue instance. If not provided, defaults to 30 seconds.


**Returns**

- result (`MemoryStoreQueue`): A [MemoryStoreQueue](MemoryStoreQueue.md) instance for the provided name.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["DataStore"]

### MemoryStoreService:GetSortedMap

Returns a [MemoryStoreSortedMap](MemoryStoreSortedMap.md) instance for the provided name.


Returns a [MemoryStoreSortedMap](MemoryStoreSortedMap.md) instance for the provided name. The
name is global within the game, so any place that uses the same name
accesses the same sorted map.


**Parameters**

- name (`string`): Name of the sorted map.


**Returns**

- result (`MemoryStoreSortedMap`): A [MemoryStoreSortedMap](MemoryStoreSortedMap.md) instance for the provided name.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["DataStore"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20J-M.md#memorystoreservice) — 3 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
