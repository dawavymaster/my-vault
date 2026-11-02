> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Custom Loading Screens

A custom loading screen replaces Roblox's default one by running a LocalScript from ReplicatedFirst, the first container replicated to the client.

- **Steps:**
  1. LocalScript in `ReplicatedFirst` clones a loading ScreenGui into PlayerGui ([[IgnoreGuiInset]] true, ScreenInsets None, top [[ScreenGui DisplayOrder]]).
  2. Call `ReplicatedFirst:RemoveDefaultLoadingScreen()`.
  3. Wait for `game:IsLoaded()` / `game.Loaded:Wait()`, optionally `ContentProvider:PreloadAsync({...})` for key UI images and sounds.
  4. Fade out ([[Tweening UI]]) and destroy.
- **Keep it short:** every second of loading loses players, especially on mobile (Retention). Preload only what the first screen needs.
- **Gotchas:**
  - Add a timeout (about 10-15 s) and a "Skip" so a stuck asset never traps a player.
  - With StreamingEnabled, the map streams in after load; do not wait for Workspace parts that may never arrive without `RequestStreamAroundAsync` or WaitForChild timeouts.
  - Put the GUI itself inside ReplicatedFirst so it is available immediately.

```lua
local RF = game:GetService("ReplicatedFirst")
local gui = script.LoadingGui:Clone()
gui.Parent = game.Players.LocalPlayer:WaitForChild("PlayerGui")
RF:RemoveDefaultLoadingScreen()
if not game:IsLoaded() then game.Loaded:Wait() end
gui:Destroy()
```

## Links
[[UI and Interface]] · [[Roblox Wiki]] · [[ScreenGuis]] · [[IgnoreGuiInset]] · [[Tweening UI]] · StreamingEnabled · Retention · [[Analytics Funnels]]
