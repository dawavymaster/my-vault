> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# SurfaceAppearance and PBR

SurfaceAppearance is a child of a MeshPart that gives it physically based rendering (PBR) textures: colour, normal, metalness and roughness maps.

- **Maps:** `ColorMap`, `NormalMap`, `MetalnessMap`, `RoughnessMap`. Typically exported from Substance Painter or Blender.
- **AlphaMode:** with `Transparency` and `MeshPart.Transparency` at 0, opaque colormap pixels stay fully opaque. At 0.02 or higher, the blend can show soft edges and occlusion can be wrong. The property text does not spell out the other mode names. `Color` tints the colormap. Checked 2026-10-22 on [SurfaceAppearance](https://create.roblox.com/docs/reference/engine/classes/SurfaceAppearance).
- **Only on MeshParts** (and some avatar items); plain parts use [[MaterialVariants and MaterialService|MaterialVariants]] instead. The look also depends on the device graphics quality.
- **Gotcha:** `ColorMapContent` and the other map contents are plugin writes. A game script cannot set them. Swap a prepared SurfaceAppearance instead.
- **Quality:** looks best with [[Lighting Technologies|Future or ShadowMap]] lighting and a good sky for reflections.
- **Performance:** each unique texture set costs memory; reuse texture sets and keep sizes at 1024 or below for small props.

## Links
[[Building and Physics]] · [[MeshParts]] · [[Roblox Materials]] · [[MaterialVariants and MaterialService]] · [[Lighting Technologies]] · [[Importing 3D Models from Blender]] · Lighting · [[Roblox Wiki]]
