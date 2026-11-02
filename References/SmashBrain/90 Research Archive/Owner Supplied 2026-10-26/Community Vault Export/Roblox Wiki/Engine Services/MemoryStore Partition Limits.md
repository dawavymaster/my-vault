> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# MemoryStore Partition Limits

> [!warning] Estimates, not a contract
> Checked 2026-10-22. [Memory stores](https://create.roblox.com/docs/cloud-services/memory-stores). The page says these numbers live on the backend and can change. Do not size a game to sit on them.

Every request hits the partition that holds the item.

- A sorted map and a queue each live on one partition. The page says throttling can start around 30,000 request units a minute on that partition. Stay well under it.
- A hash map spreads keys across partitions, so it can take more total traffic. One key is still about 5,000 writes and 15,000 reads a minute. `GetAsync` is a read. `SetAsync` and `RemoveAsync` are writes. `UpdateAsync` counts as both. `ListItemsAsync` is partition traffic, not a single key.
- The status table on the same page still describes `DataStructureRequestsOverLimit` as a 100,000 unit structure cap. The partition section says structure-level limits were replaced. Treat the error name as real and the two numbers as a doc conflict. Watch the dashboard, do not pick a number and design up to it.

`PartitionRequestsOverLimit` means a partition or a hot key. Shard the key, cache on the server, and back off. A hash map is the right structure when you do not need sort order or a queue.

## Links
[[MemoryStore Quotas]] · [[MemoryStore Hash Maps]] · [[MemoryStore Sorted Maps]] · [[MemoryStore Queues]] · [[Engine Services]]
