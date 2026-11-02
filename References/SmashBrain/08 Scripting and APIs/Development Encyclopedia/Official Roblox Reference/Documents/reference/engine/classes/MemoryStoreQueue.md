---
title: MemoryStoreQueue — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/MemoryStoreQueue.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/MemoryStoreQueue.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# MemoryStoreQueue

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/MemoryStoreQueue.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Provides access to a queue within MemoryStore.


Provides access to a queue within MemoryStore. A queue is a data structure
that provides temporary storage for arbitrary items (up to the maximum item
size -- see
[MemoryStore Limits](../../../cloud-services/memory-stores/index.md#limits-and-quotas)).
Each queue item has a numeric priority: MemoryStore retrieves items with
higher priority from the queue first, and it retrieves Items with the same
priority in order of addition.

Items in the queue can optionally be set to expire after a certain amount of
time. Expired items simply disappear from the queue as if they were never
added.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "NotReplicated"]

**Memory Category:** Instances

## Methods

### MemoryStoreQueue:AddAsync

Adds an item to the queue.


Adds an item to the queue with the given priority and expiration. Items
with a higher `priority` are retrieved from the queue before items with a
lower priority, and items with the same priority are retrieved in the
order they were added; `priority` defaults to 0. The `expiration` value,
in seconds, sets how long the item remains in the queue before it is
automatically removed. This method yields until the item has been added.


**Parameters**

- value (`Variant`): The value of the item to add to the queue.


- expiration (`int64`): Item expiration time, in seconds, after which the item will be
automatically removed from the queue.


- priority (`double`): Item priority. Items with higher priority are retrieved from the queue
before items with lower priority.


**Returns**

- result (`()`): 

**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["DataStore"]

### MemoryStoreQueue:GetSizeAsync

Gets the size of the queue.


Returns the number of items currently in the queue. By default the
returned count includes invisible items -- items that have been read with
[MemoryStoreQueue:ReadAsync()](MemoryStoreQueue.md) but not yet removed and whose
invisibility timeout has not expired. Set the `excludeInvisible` parameter
to `true` to omit these items from the count; it defaults to `false`. This
method yields until the size is retrieved.


**Parameters**

- excludeInvisible (`boolean`): Determines whether to exclude invisible items from the size count.


**Returns**

- result (`int`): The number of items currently in the queue. Items that have been read
but not yet removed (invisible items) are included in the count unless
`excludeInvisible` is `true`.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["DataStore"]

### MemoryStoreQueue:ReadAsync

Reads one or more items from the queue.


Reads one or more items from the queue as a single atomic operation.

This method does not automatically delete the returned items from the
queue but makes them invisible to other ReadAsync calls for the period of
the invisibility timeout. The items must be explicitly removed from the
queue with [MemoryStoreQueue:RemoveAsync()](MemoryStoreQueue.md) before the invisibility
timeout expires. The invisibility timeout defaults to 30 seconds unless a
different value was provided in [MemoryStoreService:GetQueue()](MemoryStoreService.md).


**Code Samples:** ["using-a-memorystorequeue"]

**Parameters**

- count (`int`): Number of items to read. The maximum allowed value of this parameter
is 100.


- allOrNothing (`boolean`): Controls the behavior of the method in the case the queue has fewer
than `count` items: if set to false the method returns all available
items; if set to true, it returns no items. The default value is
false.


- waitTimeout (`double`): The duration, in seconds, for which the method will wait if the
required number of items is not immediately available in the queue.
Reads are attempted every two seconds during this period. This
parameter can be set to zero to indicate no wait. If this parameter is
not provided or set to -1, the method will wait indefinitely.


**Returns**

- result (`Tuple`): A tuple of two elements. The first element is an array of item values
read from the queue. The second element is a string identifier that
should be passed to [MemoryStoreQueue:RemoveAsync()](MemoryStoreQueue.md) to
permanently remove these items from the queue.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["DataStore"]

### MemoryStoreQueue:RemoveAsync

Removes an item or items previously read from the queue.


Removes an item or items previously read from the queue. This method uses
the identifier returned by [MemoryStoreQueue:ReadAsync()](MemoryStoreQueue.md) to
identify the items to remove. If called after the invisibility timeout has
expired, the call has no effect.


**Code Samples:** ["using-a-memorystorequeue"]

**Parameters**

- id (`string`): Identifies the items to delete. Use the value returned by
[MemoryStoreQueue:ReadAsync()](MemoryStoreQueue.md).


**Returns**

- result (`()`): 

**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["DataStore"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20J-M.md#memorystorequeue) — 4 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
