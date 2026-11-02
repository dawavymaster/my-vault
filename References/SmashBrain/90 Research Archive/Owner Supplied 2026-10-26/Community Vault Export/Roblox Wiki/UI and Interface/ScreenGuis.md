> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# ScreenGuis

A ScreenGui is the root container for all 2D on-screen UI; nothing in a GuiObject tree shows on screen unless it sits under a ScreenGui in a player's PlayerGui.

- **What it is:** a LayerCollector. Put it in StarterGui; Roblox copies it into each player's `PlayerGui` on spawn (see [[ResetOnSpawn]]).
- **Key properties:** `Enabled`, [[ScreenGui DisplayOrder]], [[IgnoreGuiInset]], [[ScreenGui ScreenInsets]], `ZIndexBehavior` (see [[ZIndex and ZIndexBehavior]]), `ResetOnSpawn`.
- **How to use:** one ScreenGui per layer (HUD, menus, popups, loading). `Enabled` false does not render, does not take input, and does not update when properties change. Checked 2026-10-22 on [on-screen containers](https://create.roblox.com/docs/ui/on-screen-containers).
- **Join:** StarterGui copies into `PlayerGui` when the character first spawns. If `Players.CharacterAutoLoads` is false, that copy waits until `Player:LoadCharacterAsync()`.
- **Gotchas:**
  - Edit UI from a LocalScript; the server should not drive per-player UI (see [[Client-Server Model]]).
  - Toggling `Enabled = false` is cheaper than hiding many children one by one ([[UI Performance]]).
  - Reference the copy in PlayerGui, not the StarterGui template.

```lua
local gui = game.Players.LocalPlayer.PlayerGui:WaitForChild("HUD")
gui.Enabled = true
```

## Links
[[UI and Interface]] · [[Roblox Wiki]] · [[ResetOnSpawn]] · [[ScreenGui DisplayOrder]] · [[GuiInset and Safe Areas]] · [[UI Frames]] · SurfaceGui · BillboardGui · [[Client-Server Model]]
