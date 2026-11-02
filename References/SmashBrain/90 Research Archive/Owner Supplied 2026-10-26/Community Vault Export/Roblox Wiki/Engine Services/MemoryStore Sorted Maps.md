> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# MemoryStore Sorted Maps

> [!success] Checked 2026-10-22
> [MemoryStoreSortedMap](https://create.roblox.com/docs/reference/engine/classes/MemoryStoreSortedMap) and the [sorted map guide](https://create.roblox.com/docs/cloud-services/memory-stores/sorted-map).

> [!warning] Range bounds disagree
> The class page says both range bounds are exclusive. The guide's example describes the same tables as greater-than-or-equal and less-than-or-equal. Both stay.

A sorted map keeps string keys in order. A sort key is optional and may be a number or a string. A key and a sort key are each at most 128 characters. Value size and expiration are on [[MemoryStore Quotas]].

Ascending order:

- Numeric sort keys come first, ordered by that number.
- String sort keys come next, ordered by that string.
- Items with no sort key come last.
- A tie, and every item with no sort key, is alphabetical by key.

`GetAsync(key)` returns the value and the sort key. A missing key returns nil.

`SetAsync` overwrites the value and the sort key. It returns true when an existing key was replaced, and false when the key was new. The limits page calls the maximum the default expiration for this call. The method table lists `expiration` with no default.

`RemoveAsync(key)` deletes that key. It does not take a transform, and the page does not describe a retry. There is no separate clear-all method. The guide clears a map by listing keys and removing each one.

`UpdateAsync(key, transform, expiration)` passes the current value and sort key into your function. A missing key passes nil for both. Return nil to cancel. The write is kept only if that key did not change after the read. If it did, the function runs again with the latest pair. Under contention the guide retries until the write succeeds, the function returns nil, or the retry limit is hit, which returns a conflict. The pages do not publish that retry count. The result is the last value and sort key your function returned.

`GetRangeAsync(direction, count, exclusiveLowerBound?, exclusiveUpperBound?)` returns at most 200 items. Each bound is a table with `key` and/or `sortKey`. The sample reads `item.key` and `item.sortKey`.

These pages do not use the words read-your-writes. They say `UpdateAsync` feeds the callback the latest value and retries when another server changes the key. They do not say a following `GetAsync` is guaranteed to see your own `SetAsync`.

## Links
[[MemoryStoreService]] · [[MemoryStore Quotas]] · [[MemoryStore Partition Limits]] · [[MemoryStore Hash Maps]] · [[MemoryStore Queues]] · [[Ordered DataStores]] · [[Engine Services]]
