> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# UICorner

UICorner rounds the corners of its parent GuiObject, the quickest way to make UI look modern and friendly.

- **CornerRadius:** a scale uses the shortest edge. `0.5` or higher on that edge is a pill. Offset is pixels. The X radius is forced to match the Y radius. Checked 2026-10-22 on [UICorner](https://create.roblox.com/docs/reference/engine/classes/UICorner).
- **Not on a ScrollingFrame.** The class page says a UICorner cannot be applied there.
- **Clipping:** input is clipped to the rounded area. Descendants are not. A CanvasGroup is still the way to clip children to the curve.
- **Individual corners** (`TopLeftRadius` and the other three) are a Studio beta: File > Beta Features > New UI Capabilities. Writing `CornerRadius` sets all four and reads back `TopLeftRadius`. Do not set both the shorthand and the individual radii in style rules.
- **Saved values:** `CornerRadius` itself does not save. The four corner properties do.

```lua
local c = Instance.new("UICorner")
c.CornerRadius = UDim.new(0, 12)
c.Parent = panel
```

## Links
[[UI and Interface]] · [[Roblox Wiki]] · UIStroke · UIGradient · CanvasGroup · [[UI Frames]] · [[Image ScaleType and 9-Slice]]
