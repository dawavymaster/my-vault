> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Decal Transparency

> [!warning] Checked 2026-10-22
> [Decal.Transparency](https://create.roblox.com/docs/reference/engine/classes/Decal#Transparency). The property calls `LocalTransparencyModifier` a multiplier. The modifier on the same page says `1` hides the decal and `0` leaves `Transparency` unchanged.

`Transparency` is a float. `0` is completely opaque. `1` is completely transparent. The page does not publish a default. It does not say a value outside that pair is clamped. A script can read and write it. Read and write security are both `None`. It loads and saves.

The property says `LocalTransparencyModifier` acts as a multiplier for this transparency level, and that the modifier should be used when another script is likely to change the decal. The modifier property says a value of `1` makes the decal completely invisible regardless of `Transparency`, and a value of `0` makes the rendered transparency match `Transparency`. That effect is only visible to the local player and does not replicate to the server. The modifier does not load and does not save. The part's own modifier stays on [[Part Transparency]].

## Links

[[Part Transparency]] · [[Textures and Decals]] · [[Building and Physics]]
