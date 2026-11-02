---
title: MemoryStoreHashMap — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/MemoryStoreHashMap.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/MemoryStoreHashMap.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# MemoryStoreHashMap

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/MemoryStoreHashMap.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Provides access to a hash map within [MemoryStoreService](MemoryStoreService.md).


Provides access to a hash map within [MemoryStoreService](MemoryStoreService.md). A hash map is
a collection of items where string keys are associated with arbitrary values
(up to the maximum allowed size -- see
[Memory Stores](https://create.roblox.com/docs/cloud-services/memory-stores/hash-map.md%29). The keys
have no ordering guarantees.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "NotReplicated"]

**Memory Category:** Instances

## Methods

### MemoryStoreHashMap:GetAsync

Retrieves the value of a key in the hash map.


Retrieves the value of a key in the hash map.


**Code Samples:** ["getting-data-hash-map-memory-store"]

**Parameters**

- key (`string`): The key whose value you want to retrieve.


**Returns**

- result (`Variant`): The value, or `nil` if the key doesn't exist.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["DataStore"]

### MemoryStoreHashMap:ListItemsAsync

Returns a [MemoryStoreHashMapPages](MemoryStoreHashMapPages.md) object for enumerating through
items in the hash map.


Returns a [MemoryStoreHashMapPages](MemoryStoreHashMapPages.md) object for enumerating through
items in the hash map. The valid range is 1 to 200 inclusive.


**Code Samples:** ["listing-data-hash-map-memory-store"]

**Parameters**

- count (`int`): Maximum possible number of items that can be returned.


**Returns**

- result (`MemoryStoreHashMapPages`): A [MemoryStoreHashMapPages](MemoryStoreHashMapPages.md) instance that enumerates the items
as [MemoryStoreHashMapPages](MemoryStoreHashMapPages.md) instances.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["DataStore"]

### MemoryStoreHashMap:RemoveAsync

Removes an item from the hash map.


Removes an item from the hash map.


**Code Samples:** ["removing-data-hash-map-memory-store"]

**Parameters**

- key (`string`): The key to remove.


**Returns**

- result (`()`): 

**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["DataStore"]

### MemoryStoreHashMap:SetAsync

Sets the value of a key in the hash map.


Sets the value of a key in the hash map, overwriting any existing value.


**Code Samples:** ["adding-data-hash-map-memory-store"]

**Parameters**

- key (`string`): The key whose value to set.


- value (`Variant`): The value to set.


- expiration (`int64`): Item expiration in seconds, after which the item is automatically
removed from the hash map. The maximum expiration time is 45 days
(3,888,000 seconds).


**Returns**

- result (`boolean`): `true` if the key already had a value that was overwritten, or `false`
if the key was newly created.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["DataStore"]

### MemoryStoreHashMap:UpdateAsync

Retrieves the value of a key from a hash map and lets you update it to a
new value.


Retrieves the value of a key from a hash map and lets you update it to a
new value.

This method accepts a callback function that retrieves the existing key
value and passes it to a transform function, which returns the new value
for the item, with these exceptions:

- If the key does not exist, the old value passed to the function is
  `nil`.
- If the function returns `nil`, the update is canceled.

The new value is saved only if the key was not updated (for example, by a
different game server) since the moment it was read. If the value changed
in that time, the transform function is called again with the most recent
item value. This cycle repeats until the value is saved successfully or
the transform function returns `nil` to abort the operation.


**Code Samples:** ["updating-hash-map-memory-store"]

**Parameters**

- key (`string`): The key whose value you want to update.


- transformFunction (`Function`): The transform function, which you provide. This function takes the old
value as an input and returns the new value.


- expiration (`int64`): Item expiration in seconds, after which the item is automatically
removed from the hash map. The maximum expiration time is 45 days
(3,888,000 seconds).


**Returns**

- result (`Variant`): The last value returned by the transform function.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["DataStore"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20J-M.md#memorystorehashmap) — 3 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
