> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# ZIndex and ZIndexBehavior

`ZIndex` sets which GuiObject draws on top. `ZIndexBehavior` on the LayerCollector decides how that number is used. Checked 2026-10-22 on [LayerCollector](https://create.roblox.com/docs/reference/engine/classes/LayerCollector). The [enum page](https://create.roblox.com/docs/reference/engine/enums/ZIndexBehavior) only says Global overrides the depth order and Sibling orders an object against its siblings.

- **Sibling (default):** children always render above their parent. `ZIndex` only orders the children of one object.
- **Global:** every descendant is sorted by `ZIndex`, and hierarchy order breaks a tie. A child needs a `ZIndex` at least as high as its parent, or it draws underneath that parent.
- **Across ScreenGuis:** `ZIndex` does nothing between separate ScreenGuis. Use [[ScreenGui DisplayOrder]].
- **Gotchas:**
  - A popup appearing behind the HUD is almost always a DisplayOrder problem, not ZIndex.
  - Badges ("NEW!", red dots) on buttons need a higher ZIndex than the button image.
  - In Global mode, a child with lower ZIndex can vanish behind its own parent.

```lua
gui.ZIndexBehavior = Enum.ZIndexBehavior.Sibling
notifDot.ZIndex = 5
```

## Links
[[UI and Interface]] · [[Roblox Wiki]] · [[ScreenGui DisplayOrder]] · [[ScreenGuis]] · [[UI Frames]] · [[UI Notifications and Toasts]]
