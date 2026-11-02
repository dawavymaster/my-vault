> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# RunService Frame Events

RunService fires several events each frame at different points around physics and rendering. Pick the one that matches what you update.

- `PreRender` is client only and replaces `RenderStepped`. It runs before the frame is drawn, and drawing waits until those callbacks finish. Keep it short.
- `PreAnimation` runs, the engine steps the animations, then `PreSimulation` runs. The class page also says `PreAnimation` is after rendering and before physics. Checked 2026-10-22 on [RunService](https://create.roblox.com/docs/reference/engine/classes/RunService).
- `PreSimulation` replaces `Stepped`. Use it to set velocity or forces. Its `deltaTimeSim` is the physics step, not the wall-clock gap, and it can differ in Studio or at a very low frame rate. The solver may then step more than once.
- `PostSimulation` runs after physics. `Heartbeat` runs after `PostSimulation`, not at the same time. Waiting `task` threads resume on `Heartbeat`. After `Heartbeat`, the engine sends property updates for replication.
- `Stepped` and `RenderStepped` still exist. New code should use `PreSimulation` and `PreRender`.

```lua
RunService.PreRender:Connect(function(dt)
  part.CFrame *= CFrame.Angles(0, math.rad(90) * dt, 0)
end)
```

## Links
[[Engine Services]] - RunService - [[Roblox Physics]] - TweenService - [[MicroProfiler]] - [[Roblox Wiki]]
