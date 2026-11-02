> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# BasePart Material

> [!success] Checked 2026-10-22
> [BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart). `Material`, `Reflectance`, `CastShadow`, and `Transparency` all save.

`Material` sets the part's texture and its default physical properties while `CustomPhysicalProperties` is unset. The page calls Plastic the default material. Plastic has a very light texture. SmoothPlastic has none. DiamondPlate and Granite have very visible textures. Foil reflects sunlight more than the others. DiamondPlate is very dense and Wood is very light. Density decides whether the part floats in terrain water. The page says that setting `Material` and then enabling `CustomPhysicalProperties` uses that material's default physical properties. See [[CustomPhysicalProperties and Friction]] and [[Roblox Materials]].

Glass changes rendering on moderate graphics settings. It adds a little reflectiveness, similar to `Reflectance`, and perspective distortion. The effect is stronger on spheres. Semi-transparent parts behind Glass are not visible.

`Reflectance` is how much the part reflects the sky. The page describes `0` as not reflective and `1` as fully reflective. It does not publish a default, and it does not publish a cap. Reflectance still draws when the part is partly transparent. It does not draw when the part is fully transparent. The page says reflectance may or may not be ignored depending on `Material`, and it does not name which materials ignore it.

`CastShadow` is a boolean. The page does not publish a default. Turning it off can leave artifacts on the shadows that fall on that part. The page says the property is not designed for performance, and it also says that turning it off on some parts can improve performance in a complex scene. It recommends leaving the property enabled on most parts.

`Transparency` is described as a scale of `0` to `1`. `0` is opaque. `1` is not rendered. The page does not publish a default, and it does not say that a value outside that scale is clamped. A fully transparent part is not rendered. A partly transparent part still costs rendering time. Overlapping semi-transparent parts can draw in an unpredictable order.

`LocalTransparencyModifier` is a hidden multiplier that only the local client sees. It does not save, and a client write does not replicate to the server. The visible result is `1 - ((1 - Transparency) * (1 - LocalTransparencyModifier))`, and that result is clamped to `0` through `1`.

## Links
[[BaseParts]] · [[Roblox Materials]] · [[CustomPhysicalProperties and Friction]] · [[MaterialVariants and MaterialService]] · [[Lighting Technologies]]

## Left flagged
- The BasePart page says Glass changes rendering on moderate graphics settings. [[Roblox Materials]] says Glass refraction shows only on higher graphics quality. Both stay.
- `CastShadow` is described as not a performance feature, and the same paragraph says disabling it can improve performance.
- `Reflectance` is described at `0` and `1`. The page does not say whether a value outside that pair is clamped, and it does not name which materials ignore reflectance.
