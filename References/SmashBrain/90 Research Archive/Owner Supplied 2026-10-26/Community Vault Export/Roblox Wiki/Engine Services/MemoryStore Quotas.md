> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# MemoryStore Quotas

> [!success] Checked 2026-10-22
> [Memory stores](https://create.roblox.com/docs/cloud-services/memory-stores). The old "1 KB per user" and "100 units per user" lines were low.

Memory and request units are experience-wide, not per server.

| Quota | Formula |
|---|---|
| Memory | 64 KB + 1.2 KB × users |
| Request units | 1,000 + 120 × concurrent users per minute |

When people join, the extra memory is available immediately. When they leave, the quota does not shrink for eight days.

Most calls cost one unit. Exceptions:

- `GetRangeAsync` costs one unit per item returned. An empty result still costs one.
- `Queue:ReadAsync` costs the same, plus one unit every two seconds it keeps waiting. Cap that with `waitTimeout`.
- `HashMap:UpdateAsync` costs at least two.
- `HashMap:ListItemsAsync` costs partitions scanned plus items returned.

A sorted map or a queue holds at most 1,000,000 items and 100 MB. A value over 32 KB is `ItemValueSizeTooLarge`. Expiration must be from 0 to 3,888,000 seconds (45 days). The default of 45 days will fill the quota. Set the shortest time that still works, and delete items you are done with.

Writes that would grow memory fail with `TotalMemoryOverLimit`. Reads and deletes still work. `TotalRequestsOverLimit` is the experience request cap. Studio data is separate from live data, and the formulas still apply, so a one-player Studio test has a tiny quota.

One structure also has a partition cap. See [[MemoryStore Partition Limits]]. Paid headroom is Extended Services. The pricing page lists these same memory and request formulas.

## Links
[[MemoryStore Partition Limits]] · [[MemoryStoreService]] · [[MemoryStore Sorted Maps]] · [[MemoryStore Queues]] · [[MemoryStore Hash Maps]] · [[Engine Services]]
