> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# IgnoreGuiInset

`ScreenGui.IgnoreGuiInset` is the old switch. Changing it rewrites `ScreenInsets`. It does not, by itself, put (0,0) on the top pixel.

- **false (default):** the class page sets `ScreenInsets` to `CoreUISafeInsets`.
- **true:** if `ScreenInsets` is currently `CoreUISafeInsets`, it changes to `DeviceSafeInsets`. That still avoids the notch. It does not become `None`. Checked 2026-10-22 on [ScreenGui](https://create.roblox.com/docs/reference/engine/classes/ScreenGui).
- **Full-bleed cover:** set `ScreenInsets = None` yourself. `IgnoreGuiInset` does not save with the place. `ScreenInsets` does.
- **Gotchas:**
  - With the inset ignored, buttons placed near the top can sit under the topbar or a phone notch.
  - Mixing guis with and without the inset causes off-by-inset alignment bugs when you line elements up across them.
  - Read the actual inset at runtime with `GuiService:GetGuiInset()` rather than hardcoding pixels.

```lua
fadeGui.IgnoreGuiInset = true
fadeGui.ScreenInsets = Enum.ScreenInsets.None
```

## Links
[[UI and Interface]] · [[Roblox Wiki]] · [[GuiInset and Safe Areas]] · [[ScreenGui ScreenInsets]] · [[ScreenGuis]] · [[Custom Loading Screens]] · [[Roblox Topbar]]
