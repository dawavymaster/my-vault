> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# BindToClose and Server Shutdown

`game:BindToClose(fn)` runs a function when the server is shutting down, giving you a last chance to save player data.

- The server waits for bound functions for up to about 30 seconds, then closes anyway.
- Save all players in parallel (`task.spawn` per player) and wait for them, not one by one.
- `PlayerRemoving` also fires at shutdown, so guard against saving twice.
- In Studio, BindToClose fires when you stop the test; skip or shorten saves with RunService `IsStudio()` if they slow stopping down.
- Shutdowns happen on updates ("Shut down all servers" / migrate to latest), crashes and empty servers.
- Use with [[DataStore Session Locking]] to release locks.

```lua
game:BindToClose(function()
  local pending = 0
  for _, p in Players:GetPlayers() do
    pending += 1
    task.spawn(function() savePlayer(p); pending -= 1 end)
  end
  while pending > 0 do task.wait() end
end)
```

## Links
[[Engine Services]] - DataStoreService - [[DataStore Session Locking]] - [[Players Service]] - RunService - [[Live Events and Updates]] - [[Roblox Wiki]]
