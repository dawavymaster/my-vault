> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# UIStroke

UIStroke draws an outline around a GuiObject's border or around its text, giving the thick cartoon outlines common in simulator UI.

- **Properties:** `Thickness`, `Color`, `Transparency`, `ApplyStrokeMode` (`Contextual` or `Border`), `LineJoinMode` (`Round` is the default, or `Bevel`, `Miter`), `Enabled` (defaults to true).
- **Size and position:** `StrokeSizingMode` measures `Thickness` in pixels or scales it to the parent. `BorderStrokePosition` is `Center`, `Inner`, or `Outer`. `BorderOffset` adds a `UDim` offset. The class page says some properties may require the Improved UIStrokes Studio beta and does not list which ones. Checked 2026-10-22 on [UIStroke](https://create.roblox.com/docs/reference/engine/classes/UIStroke).
- **Stacking:** `ZIndex` orders sibling strokes. The same `ZIndex` has no defined order. Tweening `Thickness` on text stores many glyph sizes and can flicker.
- **ApplyStrokeMode:** on a TextLabel, `Contextual` outlines the text; `Border` outlines the box. On a Frame it always outlines the border.
- **Text outline recipe:** white text + black UIStroke of about 2-3 px reads on any background, which also helps [[UI Accessibility]].
- **Gotchas:**
  - The default thickness is pixels, so it does not shrink with Scale-sized UI on small screens. `StrokeSizingMode` can scale it to the parent. A 4 px stroke can swamp tiny phone text.
  - A UIGradient inside a UIStroke colours the stroke instead of the object.
  - It follows UICorner rounding automatically.

```lua
local s = Instance.new("UIStroke")
s.Thickness = 2
s.Color = Color3.new(0, 0, 0)
s.ApplyStrokeMode = Enum.ApplyStrokeMode.Contextual
s.Parent = titleLabel
```

## Links
[[UI and Interface]] · [[Roblox Wiki]] · UICorner · UIGradient · [[TextLabel and TextButton]] · [[UI Accessibility]] · [[Roblox Fonts and FontFace]]
