> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# RunService

RunService tells you where code is running (server, client, Studio) and gives per-frame events for loops and smooth movement.

- Context checks: `IsServer()`, `IsClient()`, `IsStudio()`, `IsRunning()`, `IsRunMode()`, `IsEdit()`.
- `IsStudio()` is the standard way to gate debug tools and test cheats so they never run live.
- Frame events: `Heartbeat`, `PreSimulation`, `PostSimulation`, `PreRender`, `PreAnimation` (details in [[RunService Frame Events]]).
- `BindToRenderStep(name, priority, fn)` / `UnbindFromRenderStep` run client code in a fixed order each frame (camera, input).
- Gotcha: per-frame code runs about 60 times a second. Disconnect connections you no longer need and avoid creating tables every frame.
- Prefer TweenService or `task.wait` loops when you do not need every frame.

```lua
local RunService = game:GetService("RunService")
if RunService:IsStudio() then print("debug on") end
local conn = RunService.Heartbeat:Connect(function(dt) --[[ step ]] end)
```

## Links
[[Engine Services]] - [[RunService Frame Events]] - TweenService - [[task Library]] - [[MicroProfiler]] - [[Client-Server Model]] - [[Roblox Wiki]]
