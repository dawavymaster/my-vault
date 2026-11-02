> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# DepthOfField Effect

DepthOfFieldEffect blurs things nearer or farther than a focus distance, like a camera lens. It makes scenes feel cinematic and hides low-detail backgrounds.

- **FocusDistance:** studs from the camera that stay sharp.
- **InFocusRadius:** studs on both sides of that distance where no blur is applied.
- **NearIntensity:** blur between the camera and the focus distance minus the radius. **FarIntensity:** blur beyond the focus distance plus the radius. The class page does not publish a 0–1 range. Checked 2026-10-22 on [DepthOfFieldEffect](https://create.roblox.com/docs/reference/engine/classes/DepthOfFieldEffect).
- **Parent:** Lighting or `CurrentCamera`, and `Enabled` true. Low-end devices can render it differently.
- **Uses:** cutscenes, photo modes, soft-focus far scenery in lobbies.
- **Gotcha:** strong FarIntensity in gameplay makes distant targets hard to see; keep low or only in cutscenes.
- **Gotcha:** quality depends on device; some low-end clients may drop it.
- **Tip:** update FocusDistance from a raycast at screen centre for an auto-focus effect.

## Links
[[Building and Physics]] · [[Post-Processing Effects]] · [[ColorCorrection and Blur Effects]] · [[Bloom and SunRays Effects]] · [[Raycasting with WorldRoot Raycast]] · Lighting · [[Roblox Wiki]]
