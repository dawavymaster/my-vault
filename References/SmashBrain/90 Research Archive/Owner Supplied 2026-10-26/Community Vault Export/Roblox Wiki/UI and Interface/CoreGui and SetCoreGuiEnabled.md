> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# CoreGui and SetCoreGuiEnabled

CoreGui is Roblox's own built-in UI (player list, backpack, chat, health bar, emotes menu, topbar); games can hide parts of it and call some core features through StarterGui.

- **Hide/show parts:** `StarterGui:SetCoreGuiEnabled(Enum.CoreGuiType.X, false)` where X is `PlayerList`, `Health`, `Backpack`, `Chat`, `EmotesMenu`, `SelfView`, `Captures`, or `AvatarSwitcher`. The health bar also stays hidden while the humanoid is at full health. Checked 2026-10-22 on [on-screen containers](https://create.roblox.com/docs/ui/on-screen-containers).
- **Touch controls:** `GuiService.TouchControlsEnabled = false` hides the default thumbstick and jump button. That is separate from `SetCoreGuiEnabled`.
- **SetCore functions:** `SendNotification`, `ResetButtonCallback` (false disables reset), `ChatMakeSystemMessage` (legacy chat), `PromptSendFriendRequest`, `PromptBlockPlayer`.
- **From a LocalScript only.** Settings apply to that client.
- **Common uses:** hide the Backpack when you have a custom hotbar, hide PlayerList for a custom leaderboard, hide Health in non-combat games.
- **Gotchas:**
  - `SetCore` errors if the core script has not registered yet; wrap in `pcall` and retry a few times.
  - You cannot hide the Roblox menu button or move core UI; design around it ([[Roblox Topbar]], [[GuiInset and Safe Areas]]).
  - Hiding chat may affect player safety features; leave it unless the design needs it ([[Community Standards]]).

```lua
local StarterGui = game:GetService("StarterGui")
StarterGui:SetCoreGuiEnabled(Enum.CoreGuiType.Backpack, false)
StarterGui:SetCoreGuiEnabled(Enum.CoreGuiType.PlayerList, false)
```

## Links
[[UI and Interface]] · [[Roblox Wiki]] · [[Roblox Topbar]] · GuiService · [[GuiInset and Safe Areas]] · [[UI Notifications and Toasts]] · [[ScreenGuis]] · [[Community Standards]]
