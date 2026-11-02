> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Bloom and SunRays Effects

BloomEffect makes bright pixels glow; SunRaysEffect draws light shafts from the sun. Both add a polished, warm look.

- **BloomEffect:** `Threshold` of 1 blooms only pure white. `Threshold` of 0 blooms every color. `Size` of 0 stops the bleed and still adjusts color. Several bloom effects compose. It draws only while enabled and parented to Lighting or `CurrentCamera`. The page does not publish a maximum intensity. Checked 2026-10-22 on [BloomEffect](https://create.roblox.com/docs/reference/engine/classes/BloomEffect).
- **Neon + Bloom:** Neon parts and bright lights are the main things that bloom. Lower Threshold to make more things glow.
- **SunRaysEffect:** the halo is blocked by objects between `CurrentCamera` and the sun. `Intensity` closer to 0 is less visible and closer to 1 is more visible. `Spread` should stay between 0 and 1. Values outside that range are undefined. It may not render on a low-end device. Same parent rule as bloom: `Lighting` or `CurrentCamera`, and `Enabled`. Checked 2026-10-22 on [SunRaysEffect](https://create.roblox.com/docs/reference/engine/classes/SunRaysEffect).

```lua
local b = Instance.new("BloomEffect")
b.Intensity, b.Size, b.Threshold = 0.6, 24, 0.9
b.Parent = game.Lighting
```

## Links
[[Building and Physics]] · [[Post-Processing Effects]] · [[ColorCorrection and Blur Effects]] · [[Roblox Materials]] · [[Sky Object and Skyboxes]] · Lighting · [[Roblox Wiki]]
