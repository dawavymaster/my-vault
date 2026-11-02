> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Instance Destroy and Cleanup

`Instance:Destroy()` permanently removes an Instance: it sets `Parent` to nil and locks it, disconnects its connections, and destroys all descendants.

- After `Destroy`, setting `Parent` errors; the Luau reference still exists but is dead - drop your references so it can be garbage collected.
- **Connections** on the destroyed Instance's own signals are disconnected automatically. Connections you made to **other** objects' signals are not - disconnect them yourself.
- **Delayed destroy:** `task.delay(5, part.Destroy, part)` or `Debris:AddItem(part, 5)`.
- `ClearAllChildren()` destroys children but keeps the parent.
- **Players leaving:** clean up per-player tables in `Players.PlayerRemoving`, or they leak.
- **Maid/Trove/Janitor pattern:** collect connections, instances and cleanup functions in one object and clean them all at once.
- `Destroying` event fires just before destruction.
- Characters are destroyed automatically on respawn (with `Workspace.PlayerCharacterDestroyBehavior` enabled), but your own connections to them may not be.

```lua
local conns = {}
table.insert(conns, part.Touched:Connect(onTouch))
table.insert(conns, RunService.Heartbeat:Connect(update))
local function cleanup()
    for _, c in conns do c:Disconnect() end
    table.clear(conns)
    part:Destroy()
end
```

## Links
[[Luau Language]] - [[Instance.new and Parent]] - [[RBXScriptSignal Connections]] - [[Luau Closures and Upvalues]] - [[Players Service]] - [[Luau Performance Tips]] - [[Roblox Wiki]]
