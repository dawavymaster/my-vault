> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# MemoryStore Queues

> [!success] Checked 2026-10-22
> [MemoryStoreQueue](https://create.roblox.com/docs/reference/engine/classes/MemoryStoreQueue) and the [queue guide](https://create.roblox.com/docs/cloud-services/memory-stores/queue).

> [!warning] At-least-once vs never twice
> The queue guide says an immediate `RemoveAsync` means you never process an item more than once. The class page says a failed step after the read, or a failed remove, can process that item again. The same guide says an item left past the invisibility timeout becomes visible again.

A queue with one name is shared by every place in the experience. Higher priority is read first. Priority defaults to 0, and that value keeps first-in, first-out order. Items with the same priority are read in the order they were added.

- `GetQueue(name, invisibilityTimeout?)` sets the timeout for reads through that instance. It defaults to 30 seconds.
- `AddAsync(value, expiration, priority?)` yields until the add finishes. An expired item disappears. The expiration range is on [[MemoryStore Quotas]]. The limits page calls the maximum the default expiration for `AddAsync`. The method table lists `expiration` with no default.
- `ReadAsync(count, allOrNothing?, waitTimeout?)` reads at most 100 items as one operation. It does not delete them. They stay invisible to other reads for the invisibility timeout. Pass the returned id to `RemoveAsync` before that timeout. After the timeout, `RemoveAsync` has no effect.
- `allOrNothing` defaults to false, so a short queue returns what it has. True returns nothing when fewer than `count` items are visible.
- `waitTimeout` defaults to -1, which waits indefinitely. Zero does not wait. While waiting, a read is attempted every two seconds. The request cost is on [[MemoryStore Quotas]].
- `GetSizeAsync(excludeInvisible?)` counts invisible items unless `excludeInvisible` is true. That argument defaults to false.
- These pages do not state a read-your-writes rule for a later read of your own add.

## Links
[[MemoryStoreService]] · [[MemoryStore Quotas]] · [[MemoryStore Partition Limits]] · [[MemoryStore Sorted Maps]] · [[MemoryStore Hash Maps]] · [[Reserved Servers]] · TeleportService · [[Engine Services]]
