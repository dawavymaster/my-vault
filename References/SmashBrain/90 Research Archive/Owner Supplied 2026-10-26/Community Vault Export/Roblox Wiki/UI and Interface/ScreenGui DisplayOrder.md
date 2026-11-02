> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# ScreenGui DisplayOrder

`DisplayOrder` is an integer that sets which ScreenGui draws on top of another; higher numbers render above lower ones.

- **Scope:** it orders whole ScreenGuis (and other LayerCollectors). Inside one ScreenGui, use [[ZIndex and ZIndexBehavior]] instead.
- **Convention:** leave gaps so you can slot layers in later, e.g. HUD 0, menus 10, popups 20, toasts 30, loading screen 100.
- **Ties:** equal DisplayOrder values have no guaranteed order, so never rely on them.
- **Gotchas:**
  - Roblox CoreGui (topbar, chat, menus) always draws above game ScreenGuis regardless of DisplayOrder.
  - A full-screen loading or fade ScreenGui needs the highest value plus [[IgnoreGuiInset]] to truly cover the screen.
  - Keep the numbers in one shared constants table in a [[ModuleScripts]] module so the team agrees on layers.

```lua
loadingGui.DisplayOrder = 100
toastGui.DisplayOrder = 30
```

## Links
[[UI and Interface]] · [[Roblox Wiki]] · [[ScreenGuis]] · [[ZIndex and ZIndexBehavior]] · [[UI Notifications and Toasts]] · [[Custom Loading Screens]] · [[ModuleScripts]]
