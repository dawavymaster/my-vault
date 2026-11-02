> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# MaterialVariants and MaterialService

A MaterialVariant is a custom PBR material that lives under MaterialService. Parts pick it by name.

> [!warning] Checked 2026-10-22
> [MaterialService](https://create.roblox.com/docs/reference/engine/classes/MaterialService) and [materials](https://create.roblox.com/docs/parts/materials). The older "variants always keep the base material's physics" line is wrong when the variant has explicit physical properties.

- A variant only works as a descendant of `MaterialService`. The name plus `BaseMaterial` is the id. Two variants with the same pair mean only one is used.
- The `GrassName` style properties are not scriptable. Set an override with `SetBaseMaterialOverride` and read it with `GetBaseMaterialOverride`. A Grass variant can only be assigned to the Grass slot.
- If the named variant is missing, the built-in material is used.
- `Use2022Materials` switches legacy materials and the 2022 set. Legacy terrain and a MaterialVariant together cost extra. If the place is still on pre-2022 terrain, do not override built-in materials. Move to the 2022 materials first.
- `CustomPhysicalProperties` applies only when it was built with explicit values. Otherwise the engine uses the MaterialService override, then the base material's defaults. A part's own custom physical properties win over the variant, then the override, then the base default.
- Renaming a variant does not update parts that already store the old name. Apply it again. The stored name is what makes a model pick up a different variant of the same name in another place. Copy the variant into that place's MaterialService or the look is missing.
- `StudsPerTile` is the texture scale. Larger means the texture looks bigger and repeats less. `MaterialPattern` is the tiling method. The class page does not list the pattern names.

## Links
[[Building and Physics]] · [[Roblox Materials]] · [[SurfaceAppearance and PBR]] · [[Roblox Terrain]] · [[Textures and Decals]] · [[Roblox Studio]] · [[Roblox Wiki]]

## Links
[[Building and Physics]] · [[Roblox Materials]] · [[SurfaceAppearance and PBR]] · [[Roblox Terrain]] · [[Textures and Decals]] · [[Roblox Studio]] · [[Roblox Wiki]]
