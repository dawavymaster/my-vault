> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# GuiInset and Safe Areas

The GuiInset is the strip of screen Roblox reserves for its topbar, and safe areas are the regions free of phone notches, rounded corners and core UI; good UI stays inside them.

- **GuiInset:** do not hardcode a top-bar height. `GetGuiInset` returns two `Vector2` values, the top-left inset and the bottom-right inset, and those values only apply to a ScreenGui whose `IgnoreGuiInset` is false. `TopbarInset` is the unoccupied top-bar rectangle and it moves when core controls show or hide. See [[GuiService Inset Queries]].
- **Safe-area options per ScreenGui ([[ScreenGui ScreenInsets]]):**
  - `CoreUISafeInsets` - avoids notches and Roblox UI. Default and right for HUD.
  - `DeviceSafeInsets` - avoids hardware cutouts only.
  - `TopbarSafeInsets` - aligns with the topbar row.
  - `None` - full screen, for backgrounds.
- **Clip:** `ClipToDeviceSafeArea` defaults to true. It is ignored when `ScreenInsets` is `None`. `SafeAreaCompatibility` defaults to `FullscreenExtension`. The class page says new work should use `ScreenInsets` instead of that extension. Checked 2026-10-22 on [ScreenGui](https://create.roblox.com/docs/reference/engine/classes/ScreenGui).
- **Legacy switch:** changing [[IgnoreGuiInset]] rewrites `ScreenInsets`. It does not by itself put (0,0) on the top pixel.
- **Gotchas:**
  - Hardcoding 36 or 58 breaks when Roblox changes the topbar again; read values at runtime.
  - Notches appear on the left or right in landscape depending on rotation.
  - Full-screen fades must use `None` or a strip of the world shows above them.

```lua
local GuiService = game:GetService("GuiService")
local topLeft, bottomRight = GuiService:GetGuiInset()
```

## Links
[[UI and Interface]] · [[Roblox Wiki]] · [[ScreenGui ScreenInsets]] · [[GuiService Inset Queries]] · [[IgnoreGuiInset]] · [[Roblox Topbar]] · [[Mobile UI Design]] · [[ScreenGuis]] · [[CoreGui and SetCoreGuiEnabled]]
