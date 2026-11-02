> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Floor Material

> [!warning] Checked 2026-10-22
> [Humanoid.FloorMaterial](https://create.roblox.com/docs/reference/engine/classes/Humanoid#FloorMaterial). When the humanoid is not standing on a floor, the value is Air. The description calls the property read-only. The dump says ReadWrite with write security None. It does not load or save.

`FloorMaterial` is the `Material` the `Humanoid` is currently standing on. It works with regular parts and with terrain voxels.

When the humanoid is not standing on a floor, the value is `Air`. The page says enum properties cannot have an empty value. A part whose material is `Air` can be confused with that result. The page says parts are not supposed to use that material.

The character model must be able to collide with the floor, or the floor is not detected. The page says this property cannot test whether the humanoid is swimming. Use `GetState` for that. See [[Humanoid States]].

The description says the property is read-only. The dump says `ReadWrite`, with read and write security both `None`. The page does not say what a script write does. It does not load and it does not save. Thread safety is `ReadSafe`. The capability is `AvatarBehavior`.

## Links

[[Auto Jump]] · [[Humanoid States]] · [[BasePart Material]] · [[Terrain Materials]] · [[Building and Physics]]
