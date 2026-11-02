> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# DataStore Session Locking

Session locking stops two servers from editing the same player's data at once, which prevents item duplication and lost progress when a player server-hops fast.

- Store a lock in the profile: `{ lockedBy = game.JobId, lockedAt = os.time() }`.
- On join, use [[DataStore UpdateAsync]]: take the lock if empty, stale (older than a few minutes) or yours; otherwise retry for a few seconds, then kick or load read-only.
- Autosaves refresh `lockedAt`; the final save on leave clears the lock.
- Libraries such as ProfileStore (successor to ProfileService) implement this for you.
- MemoryStore-based locks are an alternative but add another failure point.
- Combine with [[BindToClose and Server Shutdown]] so locks are released on shutdown.
- Duplication is a top exploit target ([[Exploits and Cheaters]]).

```lua
store:UpdateAsync(key, function(old)
  old = old or newProfile()
  if old.lockedBy and old.lockedBy ~= game.JobId and os.time() - old.lockedAt < 300 then
    return nil
  end
  old.lockedBy, old.lockedAt = game.JobId, os.time()
  return old
end)
```

## Links
[[Engine Services]] - DataStoreService - [[DataStore UpdateAsync]] - [[BindToClose and Server Shutdown]] - [[MemoryStore Hash Maps]] - [[Exploits and Cheaters]] - [[Roblox Wiki]]
