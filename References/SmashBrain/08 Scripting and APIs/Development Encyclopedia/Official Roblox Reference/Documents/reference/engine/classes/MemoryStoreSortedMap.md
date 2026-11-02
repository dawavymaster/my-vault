---
title: MemoryStoreSortedMap — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/MemoryStoreSortedMap.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/MemoryStoreSortedMap.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# MemoryStoreSortedMap

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/MemoryStoreSortedMap.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Provides access to a sorted map within [MemoryStoreService](MemoryStoreService.md).


Provides access to a sorted map within [MemoryStoreService](MemoryStoreService.md). A sorted
map is a collection of items where string keys are associated with arbitrary
values (up to the maximum allowed size -- see
[Memory Stores](https://create.roblox.com/docs/cloud-services/memory-stores/sorted-map.md%29). Each
item can also have an optional sort key, which can be a number or a string. In
the ordering of items, the sort key, if provided, takes precedence over the
key. Items with numeric sort keys are sorted before items with string sort
keys, which are sorted before items with no sort key. Items with the same sort
key and items with no sort key are arranged in alphabetical order by key.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "NotReplicated"]

**Memory Category:** Instances

## Methods

### MemoryStoreSortedMap:GetAsync

Retrieves the value and sort key of a key in the sorted map.


Retrieves the value and sort key of a key in the sorted map.


**Parameters**

- key (`string`): Key whose value and sort key to retrieve.


**Returns**

- result (`Tuple`): A tuple of two values:

- Key value, or `nil` if there's no item with the specified key.
- Sort key, or `nil` if there's no sort key associated with the
  specified key.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["DataStore"]

### MemoryStoreSortedMap:GetRangeAsync

Retrieves items within a sorted range of keys and sort keys.


Gets items within a sorted range of keys and sort keys.


**Code Samples:** ["retrieving-memorystore-keys"]

**Parameters**

- direction (`SortDirection`): Sort direction, ascending or descending.


- count (`int`): The number of items to retrieve; the maximum allowed value for this
parameter is 200.


- exclusiveLowerBound (`Variant`): **(Optional)** Lower bound, exclusive, for the returned keys. This is
provided as a table where one or both of key and sort key can be
specified: { key: string, sortKey: Variant } .


- exclusiveUpperBound (`Variant`): **(Optional)** Upper bound, exclusive, for the returned keys. This is
provided as a table where one or both of key and sort key can be
specified: { key: string, sortKey: Variant } .


**Returns**

- result (`Array`): Item keys, values and sort keys in the requested range.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["DataStore"]

### MemoryStoreSortedMap:GetSizeAsync

Gets the size of the sorted map.


Gets the size of the sorted map.


**Returns**

- result (`int`): The number of items currently stored in the sorted map.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["DataStore"]

### MemoryStoreSortedMap:RemoveAsync

Removes the provided key from the sorted map.


Removes the provided key from the sorted map.


**Parameters**

- key (`string`): Key to remove.


**Returns**

- result (`()`): 

**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["DataStore"]

### MemoryStoreSortedMap:SetAsync

Sets the value of a key.


Sets the value and sort key of the key overwriting any existing key value
and sort key.


**Parameters**

- key (`string`): Key whose value to set.


- value (`Variant`): Key value to set.


- expiration (`int64`): Item expiration, in seconds. The item is automatically removed from
the sorted map once the expiration duration is reached. The maximum
expiration time is 45 days (3,888,000 seconds).


- sortKey (`Variant`): **(Optional)** Sort key to set for this key. Accepted types are a
number (integer or decimal) or a string.


**Returns**

- result (`boolean`): `true` if the value of an existing key was overwritten, or `false` if
a new key was added to the sorted map.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["DataStore"]

### MemoryStoreSortedMap:UpdateAsync

Retrieves the value and sort key of a key from a sorted map and updates it
with a new value and sort key.


Retrieves the value and sort key of a key from a sorted map and lets you
update it to a new value and sort key via a callback function.

This method accepts a callback function that transforms the old value and
old sort key into the updated value and updated sort key as required. The
method retrieves the existing key value and sort key and passes it to the
transform function which returns the new value and sort key for the item,
with these exceptions:

- If the key does not exist, the old value and old sort key passed to the
  function will be `nil`.
- If the function returns `nil`, the update is canceled.

The new value and new sort key is saved only if the key was not updated
(e.g. by a different game server) since the moment it was read. If the
value or sort key did change, the transform function is invoked again with
the most recent item value and sort key. This cycle repeats until the
value and sort key are saved successfully or the transform function
returns `nil` to abort the operation.


**Code Samples:** ["updating-sorted-map-memory-store"]

**Parameters**

- key (`string`): Key whose value to update.


- transformFunction (`Function`): A function which you need to provide. The function takes the key's old
value and old sort key as input and returns the new value and new sort
key.


- expiration (`int64`): Item expiration time, in seconds, after which the item will be
automatically removed from the sorted map. The maximum expiration time
is 45 days (3,888,000 seconds).


**Returns**

- result (`Tuple`): The return value is a tuple of the last value and sort key returned by
the transform function.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["DataStore"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20J-M.md#memorystoresortedmap) — 3 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
