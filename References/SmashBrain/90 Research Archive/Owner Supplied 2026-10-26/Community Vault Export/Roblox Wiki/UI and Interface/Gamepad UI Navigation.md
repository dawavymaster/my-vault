> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Gamepad UI Navigation

Console and controller players move a selection highlight between GuiObjects with the D-pad or stick, so every menu must be navigable without a pointer.

- **Core pieces:**
  - `GuiObject.Selectable` - can this object receive gamepad selection (buttons are selectable by default).
  - `GuiService.SelectedObject` - the currently selected object; set it to focus a menu's first button when it opens.
  - `NextSelectionUp/Down/Left/Right` - override automatic neighbour finding.
  - `SelectionImageObject` - a custom highlight GuiObject shown around the selection (default is a plain border).
  - `SelectionGroup` and `SelectionBehaviorUp/Down/...` - keep selection inside a window.
  - `GuiService.GuiNavigationEnabled`, `AutoSelectGuiEnabled`.
- **Pattern:** on window open, `GuiService.SelectedObject = firstButton`; on close, set it to nil and return camera control.
- **Gotchas:**
  - Invisible-but-selectable buttons trap selection; set `Selectable = false` on hidden things.
  - Show controller glyphs from `UIS:GetImageForKeyCode` instead of keyboard letters ([[Detecting Input Device Type]]).
  - Console certification expects every flow (shop, settings, close) to be reachable by controller.

```lua
local GuiService = game:GetService("GuiService")
shop.Visible = true
GuiService.SelectedObject = shop.Buttons.First
```

## Links
[[UI and Interface]] · [[Roblox Wiki]] · [[User Input Service]] · [[Detecting Input Device Type]] · [[UI Menus and Windows Pattern]] · [[GuiButton Activated Event]] · [[UI Accessibility]]
