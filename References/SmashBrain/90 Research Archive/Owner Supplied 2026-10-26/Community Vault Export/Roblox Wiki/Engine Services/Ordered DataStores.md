> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Ordered DataStores

An OrderedDataStore stores only integers and can return keys sorted by value. It is the classic way to build all-time global leaderboards.

- `DataStoreService:GetOrderedDataStore(name, scope?)`.
- Values must be integers. Store a separate full profile elsewhere. There is no metadata, so `DataStoreKeyInfo` is always nil. `SetAsync` and `IncrementAsync` do not take the `userIds` argument here. Checked 2026-10-22 on [OrderedDataStore](https://create.roblox.com/docs/reference/engine/classes/OrderedDataStore).
- `GetSortedAsync(ascending, pageSize, minValue?, maxValue?)` returns pages. `ascending` true is low to high. Page size defaults to 50 and the maximum is 100. `minValue` and `maxValue` drop entries outside that range.
- Read pages with `pages:GetCurrentPage()` and `pages:AdvanceToNextPageAsync()`.
- `GetSortedAsync` uses the ordered list budget, `5 + n × 2` per minute. See [[DataStore Request Budgets]]. Refresh a board on a timer, not once per player.
- No versioning. `RemoveAsync` on an ordered key deletes it permanently. A standard store only writes a tombstone. See [[DataStore Versioning]].
- For short-lived or weekly boards, [[MemoryStore Sorted Maps]] are faster and expire on their own.

```lua
local pages = ods:GetSortedAsync(false, 50)
for rank, entry in pages:GetCurrentPage() do
  print(rank, entry.key, entry.value)
end
```

## Links
[[Engine Services]] - [[DataStore Versioning]] - DataStoreService - [[DataStore IncrementAsync]] - [[MemoryStore Sorted Maps]] - [[GetUserThumbnailAsync]] - [[Leaderstats Convention]] - [[Roblox Wiki]]
