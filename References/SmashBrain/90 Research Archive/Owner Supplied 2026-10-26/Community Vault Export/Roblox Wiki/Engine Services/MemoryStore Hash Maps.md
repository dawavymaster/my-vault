> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# MemoryStore Hash Maps

> [!success] Checked 2026-10-22
> [MemoryStoreHashMap](https://create.roblox.com/docs/reference/engine/classes/MemoryStoreHashMap) and the [hash map guide](https://create.roblox.com/docs/cloud-services/memory-stores/hash-map).

> [!warning] List pages wording
> `ListItemsAsync` returns one `MemoryStoreHashMapPages` object. The returns sentence on the same class page says the items are `MemoryStoreHashMapPages` instances. Both stay.

A hash map stores string keys with no order. A key is at most 128 characters. Value size, expiration, and request cost are on [[MemoryStore Quotas]]. Partition behavior is on [[MemoryStore Partition Limits]].

The hash map guide says this structure suits more than 1,000 keys, and it recommends a sorted map for a smaller key space. The same name is shared by every place in the experience.

- `GetAsync(key)` returns the value, or nil if the key is missing.
- `SetAsync` overwrites any existing value. It returns true when an existing value was replaced, and false when the key was new.
- `RemoveAsync(key)` deletes that key. It does not take a transform, and the page does not describe a retry. There is no separate clear-all method. The guide clears a map by listing items and removing each key.
- `UpdateAsync(key, transform, expiration)` passes the current value, or nil if the key is missing. Return nil to cancel. The write is kept only if that key did not change after the read. If it did, the function runs again with the latest value. Under contention the guide retries until the write succeeds, the function returns nil, or the retry limit is hit, which returns a conflict. The pages do not publish that retry count. The result is the last value your function returned.
- `ListItemsAsync(count)` needs a count from 1 to 200. The guide walks the pages with `GetCurrentPage`, `IsFinished`, and `AdvanceToNextPageAsync`.

These pages do not use the words read-your-writes. They say `UpdateAsync` feeds the callback the latest value and retries when another server changes the key. They do not say a following `GetAsync` is guaranteed to see your own `SetAsync`.

## Links
[[MemoryStoreService]] · [[MemoryStore Quotas]] · [[MemoryStore Partition Limits]] · [[MemoryStore Sorted Maps]] · [[MemoryStore Queues]] · [[Engine Services]]
