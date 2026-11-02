> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, art-assets, guide]
created: 2026-10-23
---
# Art - UV Unwrapping and PBR Texturing

**Use this for:** unwrapping a model in Blender and giving it realistic PBR textures in Studio with `SurfaceAppearance`.

Back to [[Art and Assets Home]] · Related: Skill - Blender and Model Making · e_surface_appearance_pbr_maps · f_modular_kit_trim_sheets

## UV rules for Roblox
- **One UV set per mesh.** Studio doesn't support more than one.
- All UVs must sit inside the **0 to 1** space. **Overlapping UVs are allowed**, so you can stack mirrored or repeated parts to save texture space.
- Don't edit the UVs or vertices of `_InnerCage` / `_OuterCage` meshes.

## Unwrapping in Blender (UV Editing workspace, Edit Mode)
1. **Mark seams:** select edges → `Ctrl+E` → **Mark Seam** (the edge turns red).
2. **Unwrap:** select faces → `U` → **Unwrap**. Then move, scale and rotate the islands in the UV Editor.
3. **Follow Active Quads:** for grid-like walls, floors and belts that use trim sheets. Set up one active face, select the rest (active face last), then `U` → Follow Active Quads.
4. **Quick projections:** Cube (crates), Sphere (eyes), Cylinder (pipes, limbs), Project from View (flat decals), **Smart UV Project** (unwraps automatically by face angle).
5. Sharing one texture or trim sheet across many meshes saves memory in Studio.

## Texture size guide
- Most textures can be up to **4096×4096**. The engine loads lower quality first and raises it based on the device.
- Suggested sizes: 5×5 stud object → **256²**, 10×10 → **512²**, 20×20 → **1024²**.
- Upload formats: `.png`, `.jpg`, `.tga`, `.bmp`.
- Built-in materials for reference: a Part shows 1024² across an 8×8 stud face. Terrain shows 512² across 8×8 studs.
- **PBR budget:** about 256² per 2×2×2 stud space. 1×1×1 → 64–128², 2×2×2 → 256², 4×4×4 → 512², 8×8×8 → **1024² (max)**.

> [!warning] Conflicting limits in Roblox docs
> The same Texture specifications page says "up to 4096×4096" in one section, but "up to 1024×1024 pixel spaces for texture maps" under UV mapping and as the PBR max. I couldn't tell which applies to SurfaceAppearance maps in games (vs avatar items). To be safe, keep PBR maps at 1024² or less.

## SurfaceAppearance (PBR) maps
| Map | Format | What it does |
|---|---|---|
| `ColorMap` (albedo) | RGB 24-bit (+ alpha) | Base color |
| `NormalMap` | RGB 24-bit, **OpenGL tangent space only** | Bumps and dents. Flat = `[127,127,255]` |
| `RoughnessMap` | 8-bit grayscale | 0 = glossy, 1 = matte |
| `MetalnessMap` | 8-bit grayscale | Use 0 or 1 (metalness workflow only) |
| `EmissiveMaskContent` | 8-bit grayscale | Glow, with `EmissiveStrength` and `EmissiveTint` |

**Setup:** in Explorer, hover the MeshPart → ⊕ → **SurfaceAppearance**, then paste each map's asset ID.
- You generally **can't change SurfaceAppearance properties from scripts at runtime** (the engine pre-processes them).
- A SurfaceAppearance **overrides** `MeshPart.TextureID`. If you use both SurfaceAppearance and a MaterialVariant, the SurfaceAppearance maps win, but the MaterialVariant's physical properties still apply.
- **AlphaMode:** `Opaque` (ignore alpha), `Overlay` (default; shows the MeshPart.Color where it's transparent), `Transparency` (cut-outs such as lace or leaves). Set `MeshPart.Transparency = 0` for hard cut-outs, or **at least 0.02** for soft blends. `TintMask` lets alpha control where the tint applies.
- **Color tint** (`SurfaceAppearance.Color`) multiplies the ColorMap and costs nothing extra. Paint near-white grayscale maps and tint them for cheap color variants.
- Roblox suggests making roughness about **0.1 rougher** if surfaces look too shiny at some angles.
- Marketplace items must keep `EmissiveStrength` between **0 and 40**.

## Sources (checked 2026-10-23)
- https://create.roblox.com/docs/art/modeling/texture-specifications
- https://create.roblox.com/docs/art/modeling/surface-appearance
- https://create.roblox.com/docs/art/blender (UV editing section)
- https://create.roblox.com/docs/parts/meshes
- https://docs.blender.org/manual/en/latest/modeling/meshes/editing/uv.html
