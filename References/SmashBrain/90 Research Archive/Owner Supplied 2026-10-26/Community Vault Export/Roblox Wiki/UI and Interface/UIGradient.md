> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# UIGradient

UIGradient applies a colour and transparency gradient to its parent GuiObject (or to a UIStroke if parented there).

- **Properties:** `Color` (ColorSequence), `Transparency` (NumberSequence), `Rotation` (degrees), `Offset` (Vector2), `Enabled`.
- **How it combines:** the gradient multiplies with the object's base colour, so use a white background or white text to show true gradient colours.
- **Typical uses:** rarity-coloured text (gold to orange for Legendary), glossy buttons, fading edges with Transparency.
- **Shine effect:** a white band in the Transparency sequence, then tween `Offset` from (-1, 0) to (1, 0) to sweep a highlight across a button ([[UI Animation Juice]]).
- **Gotchas:**
  - One UIGradient per object; stack effects with nested frames.
  - Rotating the gradient each frame in RunService for "rainbow" text is cheap-ish but adds up across many labels.

```lua
local g = Instance.new("UIGradient")
g.Color = ColorSequence.new(Color3.fromRGB(255, 215, 0), Color3.fromRGB(255, 120, 0))
g.Rotation = 90
g.Parent = legendaryLabel
```

## Links
[[UI and Interface]] · [[NumberSequence]] · [[ColorSequence]] · [[Roblox Wiki]] · UIStroke · UICorner · [[UI Animation Juice]] · [[Tweening UI]] · RunService
