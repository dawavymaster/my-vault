> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# DataStoreService

DataStoreService is Roblox's built-in persistent key-value storage, used to save player progress across sessions and servers. Server only.

- Get a store: `DataStoreService:GetDataStore(name, scope?)`; ordered: `GetOrderedDataStore(name)`.
- Core calls: [[DataStore GetAsync and SetAsync]], [[DataStore UpdateAsync]], [[DataStore IncrementAsync]], `RemoveAsync`.
- Every call yields and can fail: always wrap in `pcall` and retry with backoff.
- Calls are rate limited per server ([[DataStore Request Budgets]]) and again for the whole experience plus Open Cloud ([[DataStore Experience Limits]]). Size and per-key throughput are [[DataStore Limits]]. Failures are [[DataStore Error Codes]].
- Keys are versioned for about 30 days ([[DataStore Versioning]]).
- To use in Studio, enable "Studio Access to API Services" in Game Settings (it writes to the live data, so consider a separate test store).
- Production pattern: load once on join, keep in memory, autosave every few minutes, save on leave and [[BindToClose and Server Shutdown]], with [[DataStore Session Locking]].
- Pass `userIds` to SetAsync so [[Right to Be Forgotten]] requests can find data.

```lua
local store = game:GetService("DataStoreService"):GetDataStore("PlayerData_v1")
local ok, data = pcall(store.GetAsync, store, "u_" .. player.UserId)
```

## Links
[[Engine Services]] - [[DataStore UpdateAsync]] - [[DataStore Request Budgets]] - [[DataStore Session Locking]] - [[MemoryStoreService]] - [[Ordered DataStores]] - [[Right to Be Forgotten]] - [[Roblox Wiki]]
