> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Corner Radius

> [!warning] Checked 2026-10-22
> [UICorner.CornerRadius](https://create.roblox.com/docs/reference/engine/classes/UICorner#CornerRadius) on the [UICorner](https://create.roblox.com/docs/reference/engine/classes/UICorner) class page. The four individual radii are Studio beta.

`CornerRadius` is a `UDim`. It is ReadWrite, read and write security are both None, and thread safety is ReadSafe. It can load. It does not save. The page does not publish a default, and it does not publish a numeric maximum.

It is a shorthand for the four individual corner radii. Writing it sets `TopLeftRadius`, `TopRightRadius`, `BottomRightRadius`, and `BottomLeftRadius` to the same value. Reading it returns `TopLeftRadius`. Those four properties are also `UDim`, ReadWrite, security None, and they load and save. Each is currently in beta. The page says to enable New UI Capabilities in Studio's beta features. Setting `CornerRadius` overwrites all four. The page says not to configure `CornerRadius` and the individual radii in style rules at the same time.

For a circular corner, the page calculates each `UDim` this way. The radius of the X axis is always the same as the radius of the Y axis. Scale rounding always applies to the minimum of the width and the height. The corner is a pill when that calculated result is greater than half of the rectangle's minimum width or height. The page does not say the value is clamped, and it does not name a pixel cap.

The class page says a `UICorner` cannot be applied to a `ScrollingFrame`. Clipping stays on [[Gui Rotation]].

## Links

UICorner · [[UDim]] · [[Gui Rotation]] · [[UI and Interface]]
