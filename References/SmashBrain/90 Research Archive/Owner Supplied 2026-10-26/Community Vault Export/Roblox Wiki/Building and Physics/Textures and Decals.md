> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Textures and Decals

Decals and Textures put an image on one face of a part. A Decal stretches the image across the face; a Texture tiles it.

- **Shared properties:** `Face`, `Color3`, `Transparency`, `ZIndex`. `Color3` tints the image. It does not freely recolor an image that is not white. `Transparency` 0 is opaque and 1 is invisible. `TextureContent` can be an asset URI or an EditableImage. Checked 2026-10-22 on [Decal](https://create.roblox.com/docs/reference/engine/classes/Decal).
- **Decal extras:** `Rotation` is clockwise degrees. `UVOffset` and `UVScale` move and scale the image. `EmissiveStrength` defaults to 1. A negative strength is treated as 0, and 0 turns the glow off. `Shiny` and `Specular` are deprecated.
- **Texture only:** `StudsPerTileU/V` and `OffsetStudsU/V` (scroll these for moving conveyor or water effects).
- **Use for:** signs, logos, posters, grime, floor tiles, cheap detail without extra parts.
- **Gotcha:** both are flat on the face, so they never z-fight with their own part. Two Decals on one face sort by ZIndex.
- **Gotcha:** images go through moderation; a rejected image shows blank.
- **For 3D-looking surfaces** use [[MaterialVariants and MaterialService]] or [[SurfaceAppearance and PBR]].
- **SurfaceGui** is the alternative when you need text or UI on a part.

## Links
[[Building and Physics]] · [[Roblox Materials]] · [[MaterialVariants and MaterialService]] · [[Z-Fighting Avoidance]] · [[BaseParts]] · [[ScreenGuis]] · [[Roblox Wiki]]
