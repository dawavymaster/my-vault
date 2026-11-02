> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# DataStore UpdateAsync

`UpdateAsync` reads the current value and writes a new one through a transform function, safely handling writes from multiple servers. It is the recommended way to save player data.

- Signature: `UpdateAsync(key, function(oldValue, keyInfo) return newValue, userIds?, metadata? end)`.
- The transform may run more than once if another server wrote first, so it must be pure (no side effects).
- Return `nil` to cancel the write (e.g. the stored data is newer than yours).
- The transform must not yield (no `task.wait`, no other async calls).
- Counts against both read and write budgets.
- Use it for [[DataStore Session Locking]]: check a lock field, refuse if another server holds it.

```lua
store:UpdateAsync(key, function(old)
  if old and old.version > data.version then return nil end
  data.version += 1
  return data
end)
```

## Links
[[Engine Services]] - DataStoreService - [[DataStore GetAsync and SetAsync]] - [[DataStore Session Locking]] - [[DataStore IncrementAsync]] - [[DataStore Request Budgets]] - [[Roblox Wiki]]
