> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# UDim2 Scale vs Offset

Every GuiObject's `Size` and `Position` is a UDim2: a Scale part (fraction of the parent) plus an Offset part (logical pixels) on each axis. The resolved size is `Scale * parent + Offset` on each axis. Choosing between them decides whether UI fits every screen. Checked 2026-10-22 on [UDim2](https://create.roblox.com/docs/reference/engine/datatypes/UDim2).

- **Scale:** `0.5` = half the parent. Adapts to phones, tablets and 4K, but changes shape with aspect ratio.
- **Offset:** logical pixels, stored as an integer on each [[UDim]]. Looks right on your monitor and tiny on a 4K TV or huge on a phone.
- **Rule of thumb:** Scale for size and position, then lock the shape with [[UIAspectRatioConstraint]] and clamp extremes with [[UISizeConstraint]]. Use Offset for small fixed things (padding, stroke widths, gaps).
- **Constructors:** `UDim2.new(xs, xo, ys, yo)`, `UDim2.new(xUDim, yUDim)`, `UDim2.fromScale(x, y)`, `UDim2.fromOffset(x, y)`. Omitted numbers default to 0. `.X` is `.Width` and `.Y` is `.Height`.
- **Lerp:** `Lerp(goal, alpha)` interpolates each axis. `alpha` should be 0 to 1. The page does not say what a value outside that range does.
- **Gotchas:**
  - Studio's default sizes are Offset; plugins like AutoScale Lite convert them.
  - Check with the Studio device emulator on a phone and a 1080p screen before shipping ([[Mobile UI Design]]).
  - [[UIScale]] can scale an Offset-built UI uniformly as an alternative approach.

```lua
frame.Size = UDim2.fromScale(0.3, 0.4)
frame.Position = UDim2.fromScale(0.5, 0.5)
frame.AnchorPoint = Vector2.new(0.5, 0.5)
```

## Links
[[UI and Interface]] · [[UDim]] · [[Roblox Wiki]] · [[AnchorPoint]] · [[UIAspectRatioConstraint]] · [[UISizeConstraint]] · [[UIScale]] · [[Mobile UI Design]] · [[Studio Plugins]]
