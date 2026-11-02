> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# UIShadow

> [!success] Checked 2026-10-22
> [UI appearance modifiers](https://create.roblox.com/docs/ui/layout-and-appearance).

`UIShadow` draws a shadow for its parent. `Mode` `Shape` follows the rectangle, including a UICorner or a rotated parent. `Mode` `Text` follows glyphs on a text object and ignores `Spread`, `Inset`, and `ShowBehindParent`. Other classes do not draw a text shadow.

`BlurRadius` is a `UDim`. Its scale uses the shorter of the parent's width and height. `Inset` true draws the shadow inside the parent. `ShowBehindParent` false masks the shadow directly behind a transparent parent. It has no effect on inset or text shadows.

Sibling shadows with the same `ZIndex` have no defined order. Some features need File > Beta Features > Upgraded UIShadows. The page does not list which ones. `UIShadow` does not support `Path2D` or textures.

## Links
UICorner · UIGradient · [[ZIndex and ZIndexBehavior]] · [[UI and Interface]]
