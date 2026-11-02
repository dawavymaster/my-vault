> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# GuiService Inset Queries

> [!success] Checked 2026-10-22
> [GuiService](https://create.roblox.com/docs/reference/engine/classes/GuiService).

`GetGuiInset()` returns two `Vector2` values: the inset from the top-left corner, then the inset from the bottom-right. Those numbers only affect a ScreenGui whose `IgnoreGuiInset` is false. Do not treat the first value's Y as a permanent top-bar height.

`GetInsetArea(screenInsets)` returns the usable `Rect` for that [[ScreenGui ScreenInsets]] mode. The rect is relative to the `CoreUISafeInsets` area, so `None` can start at a negative position. The numbers in the class-page sample are one screen's result. They are not limits.

`TopbarInset` is the unoccupied rectangle between the left-most Roblox controls and the device safe area. It changes when health display, `SetCoreGuiEnabled`, or the size of the Roblox controls changes. Connect `GetPropertyChangedSignal("TopbarInset")` instead of reading it once.

## Links
[[GuiInset and Safe Areas]] · [[ScreenGui ScreenInsets]] · [[IgnoreGuiInset]] · [[Roblox Topbar]] · GuiService · [[UI and Interface]]
