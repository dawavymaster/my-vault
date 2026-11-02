> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# StarterGui and StarterPack

StarterGui holds ScreenGuis copied into each player's `PlayerGui`; StarterPack holds Tools copied into each player's `Backpack`.

- StarterGui contents are copied on each spawn. Set `ScreenGui.ResetOnSpawn = false` to keep UI state across deaths.
- `StarterGui:SetCoreGuiEnabled(Enum.CoreGuiType.Backpack, false)` hides built-in UI (Backpack, PlayerList, Chat, Health).
- `StarterGui:SetCore("SendNotification", {Title=..., Text=...})` shows a toast; `SetCore` can fail early, so retry with `pcall`.
- StarterPack tools are given again every respawn. That player's `StarterGear` is copied into the backpack on the same spawn. See [[Backpack and StarterGear]]. For owned tools, clone from ServerStorage into `Backpack` on `CharacterAdded`.
- Edit live UI through `player.PlayerGui`, not StarterGui.

```lua
local SG = game:GetService("StarterGui")
pcall(SG.SetCoreGuiEnabled, SG, Enum.CoreGuiType.Backpack, false)
```

## Links
[[Engine Services]] - StarterPlayer - [[ScreenGuis]] - GuiService - ServerStorage - [[Backpack and StarterGear]] - [[Tools]] - [[Mobile UI Design]] - [[Roblox Wiki]]
