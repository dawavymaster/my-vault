> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Humanoid HipHeight and FloorMaterial

> [!success] Checked 2026-10-22
> [Humanoid](https://create.roblox.com/docs/reference/engine/classes/Humanoid).

`HipHeight` is how many studs the root sits off the ground while standing. The rig type changes the formula.

- R15 ignores leg height. Height is `0.5 * RootPart.Size.Y + HipHeight`.
- R6 adds the offset on top of the leg. Height is `LeftLeg.Size.Y + 0.5 * RootPart.Size.Y + HipHeight`.

`FloorMaterial` is the material under the feet, including terrain. The description calls it read-only, and it does not save. When the humanoid is not standing, the value is `Air` because an enum cannot be empty. A part is not supposed to use the Air material, so do not treat Air as "standing on an Air part."

The character must be able to collide with the floor or the material is not detected. This property cannot tell you the humanoid is swimming. Use `GetState` for that.

## Links
[[Humanoid Basics]] · [[R6 and R15 Rigs]] · [[Roblox Terrain]] · [[Building and Physics]]
