> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Post-Processing Effects

Post-processing effects are full-screen filters applied after the 3D scene is drawn: Bloom, ColorCorrection, DepthOfField, SunRays and Blur.

- **Where:** parent to `Lighting` for everyone, or to `workspace.CurrentCamera` from a LocalScript for one player only.
- **Classes:** `BloomEffect`, `ColorCorrectionEffect`, `DepthOfFieldEffect`, `SunRaysEffect`, `BlurEffect`.
- **Toggle:** every effect has `Enabled`; tween numeric properties for transitions.
- **Use cases:** mood per zone, damage flashes, menus with blurred background, cinematic focus.
- **Performance:** each effect costs GPU time; mobile users notice. Keep a small stack.
- **Gotcha:** some effects are reduced or skipped at low graphics quality, so never put essential info in them.

## Links
[[Building and Physics]] · [[Bloom and SunRays Effects]] · [[ColorCorrection and Blur Effects]] · [[DepthOfField Effect]] · [[Lighting Technologies]] · [[Atmosphere Object]] · Lighting · TweenService · [[Roblox Wiki]]
