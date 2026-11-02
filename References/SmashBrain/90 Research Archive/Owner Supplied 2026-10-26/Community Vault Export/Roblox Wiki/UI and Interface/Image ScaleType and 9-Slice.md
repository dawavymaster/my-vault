> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Image ScaleType and 9-Slice

`ScaleType` controls how an image fills its box; the `Slice` mode (9-slice) keeps corners crisp while the middle stretches, which is how resizable panels and buttons are made.

- **Enum.ScaleType:** `Stretch` (default, distorts), `Fit` (keeps aspect, letterboxes), `Crop` (keeps aspect, fills and cuts), `Tile` (repeats at `TileSize`), `Slice` (9-slice).
- **9-slice setup:** set `ScaleType = Slice` and `SliceCenter` to a Rect in image pixels marking the stretchable middle. `SliceScale` scales the corner size.
- **When to use:** Fit for icons, Crop for backgrounds and portraits, Tile for patterns, Slice for every panel and button frame.
- **Gotchas:**
  - SliceCenter is in source pixels; if Roblox downscales your upload, the corners shift. Upload at the size you measured.
  - A 9-slice panel can replace a stack of UICorner + UIStroke + UIGradient and gives you hand-drawn styling the modifiers cannot.

```lua
panel.ScaleType = Enum.ScaleType.Slice
panel.SliceCenter = Rect.new(32, 32, 96, 96)
panel.SliceScale = 0.5
```

## Links
[[UI and Interface]] · [[Roblox Wiki]] · [[ImageLabel and ImageButton]] · UICorner · [[UI Frames]] · [[UI Icon Style Consistency]]
