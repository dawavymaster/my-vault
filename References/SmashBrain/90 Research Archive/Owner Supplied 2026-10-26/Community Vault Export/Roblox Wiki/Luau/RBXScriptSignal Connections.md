> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# RBXScriptSignal Connections

Roblox events are `RBXScriptSignal` objects; you subscribe with `:Connect`, `:Once` or `:Wait`, and unsubscribe with the returned connection's `:Disconnect()`.

- `signal:Connect(f)` - calls `f` every time; returns an `RBXScriptConnection`.
- `signal:Once(f)` - calls once, then auto-disconnects.
- `signal:Wait()` - yields the current thread until the next fire and returns its arguments.
- `signal:ConnectParallel(f)` - runs in parallel inside an Actor ([[Luau Parallel Luau and Actors]]).
- `connection:Disconnect()`; `connection.Connected` tells whether it is still active.
- Handlers run in new threads, so they can yield; errors in one handler do not stop others.
- **Leaks:** connections live until disconnected or until the Instance owning the signal is destroyed. Global signals (`RunService.Heartbeat`, `Players.PlayerAdded`) never die - store and disconnect their connections.
- **Property changes:** `inst:GetPropertyChangedSignal("Health")`; `Changed` fires for any property.
- **Race:** connect `PlayerAdded` and also loop existing `Players:GetPlayers()` so early joiners are not missed.
- Custom signals: BindableEvent or a pure-Luau Signal module.

```lua
local Players = game:GetService("Players")
local function onPlayer(p) print("joined", p.Name) end
Players.PlayerAdded:Connect(onPlayer)
for _, p in Players:GetPlayers() do task.spawn(onPlayer, p) end
```

## Links
[[Luau Language]] - [[Instance Destroy and Cleanup]] - [[Luau Closures and Upvalues]] - [[Instance Attributes]] - [[Players Service]] - RunService - [[Roblox Wiki]]
