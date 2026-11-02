> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Terrain Materials

> [!warning] Checked 2026-10-22
> [Terrain](https://create.roblox.com/docs/reference/engine/classes/Terrain). `MaterialColors` is described as not scriptable. Its dump says ReadWrite. `GetMaterialColor` rejects Air and Water. `SetMaterialColor` does not repeat that.

`Terrain.MaterialColors` is the editor for material colors. The description says scripts cannot edit it. Use `GetMaterialColor` and `SetMaterialColor` instead. The property dump says the type is a BinaryString, the access is ReadWrite, the write security is None, and the value can load and save.

`GetMaterialColor(material)` returns the current `Color3` tint on that material's base texture. Security is None and the call is thread safe. Passing Air or Water throws, because those materials do not support custom colors. The page does not list the materials that do.

`SetMaterialColor(material, value)` shifts that material's base color toward the `Color3` you pass. Security is None. The call is not thread safe. The method text does not say that Air or Water throw.

`WaterColor` is a separate tint on terrain water. It blends with the water's base appearance. The default is `[0.05, 0.33, 0.36]`, a dark teal. The property is ReadWrite, security None, and it saves. Wave size and transparency stay on [[Terrain Water]].

## Links
[[Terrain Water]] · [[Terrain WriteVoxels and FillBlock]] · [[Roblox Terrain]] · [[Building and Physics]]
