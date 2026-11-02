> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# DataStore IncrementAsync

`IncrementAsync` atomically adds an integer to a stored number and returns the new value. Good for global counters and leaderboard scores.

- Signature: `IncrementAsync(key, delta?, userIds?, options?)`; `delta` defaults to 1.
- The stored value must be an integer (or empty); it errors on tables.
- Atomic: safe when many servers increment the same key.
- Works on normal stores and on [[Ordered DataStores]] (handy for leaderboards).
- Uses the write budget, and the same key still has a write cooldown, so batch increments (e.g. add up locally and flush every minute).
- Not for full player profiles; use [[DataStore UpdateAsync]] there.

```lua
local ods = DataStoreService:GetOrderedDataStore("TotalWins")
pcall(ods.IncrementAsync, ods, tostring(player.UserId), 1)
```

## Links
[[Engine Services]] - DataStoreService - [[Ordered DataStores]] - [[DataStore UpdateAsync]] - [[DataStore Request Budgets]] - [[MemoryStore Sorted Maps]] - [[Roblox Wiki]]
