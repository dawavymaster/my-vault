> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Luau Parallel Luau and Actors

Parallel Luau lets scripts under `Actor` instances run on multiple CPU cores during a parallel phase, for heavy independent work like many NPCs or raycasts.

- **Actors:** a script under an Actor still runs serially until `task.desynchronize()` or `ConnectParallel`. Scripts in the same Actor never run at the same time. See [[Actor Thread Safety]].
- **Rules in parallel:** `require` is not allowed after `desynchronize`. An API with no thread-safety tag is Unsafe. Checked 2026-10-22 on [Parallel Luau](https://create.roblox.com/docs/scripting/multithreading).
- **Communication:** `Actor:SendMessage(topic, ...)` / `Actor:BindToMessage(topic, f)`; `SharedTable` for shared data between actors.
- ModuleScripts are required separately in each Actor, so module state is **not** shared.
- Worth it only for big CPU loads; measure with the [[MicroProfiler]] first.

```lua
-- Script inside an Actor
RunService.Heartbeat:ConnectParallel(function()
    local result = workspace:Raycast(origin, dir) -- parallel-safe read
    task.synchronize()
    -- now safe to write properties
end)
```

## Links
[[Luau Language]] - [[Actor Thread Safety]] - [[task Library]] - [[RBXScriptSignal Connections]] - [[Luau Performance Tips]] - [[Luau Native Code Generation]] - [[MicroProfiler]] - [[Roblox Wiki]]
