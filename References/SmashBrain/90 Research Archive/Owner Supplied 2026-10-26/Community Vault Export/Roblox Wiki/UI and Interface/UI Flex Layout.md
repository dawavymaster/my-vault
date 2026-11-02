> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# UI Flex Layout

Flex layout in Roblox is UIListLayout's flex mode plus the UIFlexItem modifier, giving CSS-flexbox-style grow, shrink, wrap and spacing.

- **On UIListLayout:** `HorizontalFlex` / `VerticalFlex` (`None`, `Fill`, `SpaceAround`, `SpaceBetween`, `SpaceEvenly`), `Wraps` (wrap to new lines), `ItemLineAlignment`.
- **UIFlexItem (child of an item):** `FlexMode` overrides the list for that one object. `Grow` is a 1:0 ratio and will not shrink below its basis size, so a small container overflows. `Shrink` is 0:1 and will not grow, so a large container leaves a gap. `Fill` is 1:1. `Custom` is the only mode that reads `GrowRatio` and `ShrinkRatio`. Checked 2026-10-22 on [UIFlexItem](https://create.roblox.com/docs/reference/engine/classes/UIFlexItem).
- **Typical uses:** a search bar that fills leftover width beside fixed buttons; a tab bar where tabs share width evenly; tag chips that wrap.
- **Gotchas:**
  - Flex only works through a UIListLayout; UIGridLayout ignores UIFlexItem.
  - Grow uses spare space, so items need a sensible base Size first.
  - Combine with [[UISizeConstraint]] to stop items growing absurdly wide on ultrawide screens.

```lua
list.HorizontalFlex = Enum.UIFlexAlignment.Fill
local flex = Instance.new("UIFlexItem")
flex.FlexMode = Enum.UIFlexMode.Grow
flex.Parent = searchBox
```

## Links
[[UI and Interface]] · [[Roblox Wiki]] · UIListLayout · [[UI Layouts]] · [[UISizeConstraint]] · [[UIPadding]]
