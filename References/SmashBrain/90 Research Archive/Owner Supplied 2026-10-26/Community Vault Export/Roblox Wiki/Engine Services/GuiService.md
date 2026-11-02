> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# GuiService

GuiService covers engine-level GUI behavior: gamepad UI selection, the Roblox menu, top bar insets and inspect menus. Mostly client side.

- `GuiService.SelectedObject` sets which GuiObject the gamepad cursor is on; needed for console navigation.
- `GuiService.MenuIsOpen`, `MenuOpened` / `MenuClosed` events (pause gameplay feel while the Roblox menu is open).
- `GetGuiInset` returns the top-left and bottom-right insets, and only for a ScreenGui with `IgnoreGuiInset` false. `GetInsetArea` and `TopbarInset` are the current queries. See [[GuiService Inset Queries]].
- `GuiService:InspectPlayerFromUserId(userId)` opens the avatar inspect menu.
- `GuiService:IsTenFootInterface()` detects console (TV) UI.
- `GuiService.AutoSelectGuiEnabled` controls auto gamepad selection.

```lua
local GS = game:GetService("GuiService")
if GS:IsTenFootInterface() then GS.SelectedObject = playButton end
```

## Links
[[Engine Services]] - [[GuiService Inset Queries]] - [[GuiInset and Safe Areas]] - [[ScreenGuis]] - [[User Input Service]] - ContextActionService - [[StarterGui and StarterPack]] - [[Roblox Wiki]]
