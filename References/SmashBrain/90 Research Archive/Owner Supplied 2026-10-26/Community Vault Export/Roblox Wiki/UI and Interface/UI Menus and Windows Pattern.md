> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# UI Menus and Windows Pattern

Most game menus (shop, pets, settings, codes) follow one window pattern managed by a single client-side UI controller so only one window is open at a time.

- **Window anatomy:** backdrop dimmer, panel ([[UI Frames]] with UICorner / 9-slice), title, big close "X", tab row ([[UIPageLayout]] or visibility swap), content area ([[ScrollingFrame and AutomaticCanvasSize]]).
- **Controller module:** one [[ModuleScripts]] module with `open(name)`, `close()`, `toggle(name)`; opening a window closes the current one. HUD buttons only call the controller.
- **Open/close animation:** scale from about 0.8 to 1 with Back easing plus fade ([[Tweening UI]]); keep it under about 0.25 s.
- **Close paths:** X button, clicking the dimmer, Escape / gamepad B, and walking away for world-triggered shops.
- **Gotchas:**
  - Set `ResetOnSpawn = false` so death does not close or duplicate windows ([[ResetOnSpawn]]).
  - On gamepad, set `GuiService.SelectedObject` on open and clear it on close ([[Gamepad UI Navigation]]).
  - Disable player movement or camera input only if the window is truly modal.

```lua
local UI = {}
local current
function UI.open(name)
    if current then current.Visible = false end
    current = windows[name]
    current.Visible = true
end
return UI
```

## Links
[[UI and Interface]] · [[Roblox Wiki]] · [[ModuleScripts]] · [[Tweening UI]] · [[ResetOnSpawn]] · [[Gamepad UI Navigation]] · [[Simulator HUD Layout]] · [[UIPageLayout]]
