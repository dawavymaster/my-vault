> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# ReplicatedFirst

ReplicatedFirst replicates to the client, and not back to the server, before anything else. It is the place for a custom loading screen and the LocalScripts that have to run first.

> [!success] Checked 2026-10-22
> [ReplicatedFirst](https://create.roblox.com/docs/reference/engine/classes/ReplicatedFirst).

- A LocalScript here runs before the rest of the place arrives. Anything it needs should also live in ReplicatedFirst. Otherwise `WaitForChild` waits out the early start.
- `RemoveDefaultLoadingScreen` hides the default screen immediately. If anything is parented here, that screen still disappears after a few seconds even when you never call it.
- Do not remove the default screen unless your own screen is already showing. Players will otherwise see the world stream in.
- Keep it small. Other containers may not exist yet. Use `WaitForChild`, `game:IsLoaded()`, and `game.Loaded:Wait()`.
- Do not hold players on a loading screen too long. It hurts [[Retention Metrics]].

```lua
local RF = game:GetService("ReplicatedFirst")
RF:RemoveDefaultLoadingScreen()
if not game:IsLoaded() then game.Loaded:Wait() end
```

## Links
[[Engine Services]] - ReplicatedStorage - [[StarterGui and StarterPack]] - [[ScreenGuis]] - [[Retention Metrics]] - [[Roblox Wiki]]
