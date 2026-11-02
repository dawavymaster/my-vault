> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# ColorCorrection and Blur Effects

ColorCorrectionEffect grades the whole screen's colour; BlurEffect blurs it. Both are simple and very useful for mood and UI focus.

- **ColorCorrectionEffect:** several can be on at once and they compose. `Brightness` of `-1` is black and `1` is white. `Saturation` below `0` dulls color and reaches full grey at `-1`. Values above `1` are more vivid. The page does not publish a saturation cap. `Contrast` below `0` flattens and above `0` increases separation. `TintColor` multiplies the RGB channels. Checked 2026-10-22 on [ColorCorrectionEffect](https://create.roblox.com/docs/reference/engine/classes/ColorCorrectionEffect).
- **BlurEffect:** only one blur applies. The instance with the greatest `Size` wins. `Size` is the radius in pixels. The page does not publish a maximum. Checked 2026-10-22 on [BlurEffect](https://create.roblox.com/docs/reference/engine/classes/BlurEffect).
- **Where they draw:** both need `Enabled` and a parent of `Lighting` or `CurrentCamera`. A blur on `CurrentCamera` from a LocalScript stays on that client. Studio quality level can change how they look.

```lua
local blur = Instance.new("BlurEffect")
blur.Size = 0
blur.Parent = workspace.CurrentCamera
TweenService:Create(blur, TweenInfo.new(0.2), {Size = 16}):Play()
```

## Links
[[Building and Physics]] · [[Post-Processing Effects]] · [[Bloom and SunRays Effects]] · [[DepthOfField Effect]] · [[ScreenGuis]] · TweenService · [[Roblox Wiki]]
