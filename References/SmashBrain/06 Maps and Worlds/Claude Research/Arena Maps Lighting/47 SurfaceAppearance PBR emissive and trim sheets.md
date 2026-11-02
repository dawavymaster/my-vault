---
title: SurfaceAppearance, PBR, emissive maps and trim sheets
tags: [roblox, materials, pbr, surfaceappearance, emissive, trim-sheet, research, track-n]
date: 2026-10-25
---
# SurfaceAppearance, PBR, emissive maps and trim sheets

## Purpose
Use Roblox's per-mesh PBR system for SMASH's Blender map meshes: trim sheets for building kits, unique maps for hero props, emissive masks for signs and windows, and alpha overlay tinting for colour variants.

## Mechanism (own words)
**What a SurfaceAppearance does**
- It overrides a MeshPart's look with PBR maps: `ColorMap` (albedo, with alpha), `NormalMap`, `RoughnessMap` and `MetalnessMap`.
- Newer `*Content` variants accept asset URIs or EditableImages.

**Alpha and tinting**
- `AlphaMode` controls how the colour map's alpha is used.
- In Overlay mode, the alpha marks which areas get tinted by the part colour or the SurfaceAppearance `Color` property.
- Duvall Drive used this to make leather and fabric variations from one texture set.

**Emissive maps**
- `EmissiveMaskContent` is a greyscale mask (white means fully emissive).
- `EmissiveStrength` is a multiplier. Too high clamps to white.
- `EmissiveTint` colours the glow.
- MaterialVariant has the same three emissive properties.

**Other properties**
- `ResampleMode` controls filtering.
- `TexturePackContent` is engine-managed packed texture storage. Don't set it.

**Duvall Drive's three-way split for materials**
1. SurfaceAppearance with unique 1:1 maps for hero meshes (a marble statue).
2. SurfaceAppearance with shared **trim maps** for many meshes (wood trim on furniture and architecture).
3. **MaterialVariants** for shared tiling materials on parts and terrain.

**Trim-sheet rules**
- Keep trims clean and generic; specific grime reveals the repeat.
- Use a 1:1 map when an asset needs heavy unique wear.
- Shrink colour, roughness and metalness maps by 1 to 2 sizes where quality allows.
- Delete auto-imported TextureIDs when applying a packaged SurfaceAppearance, or duplicate textures bloat memory.

**Instancing.** Meshes with the same MeshId and an identical SurfaceAppearance are drawn in one draw call (see [51](51%20Draw%20calls%20and%20instancing%20for%20map%20kits.md)).

## Application to Smash Universe
SMASH maps are built from Blender FBX with embedded textures (`M186_*`, Kahndaq 196, Gotham baked meshes). Proposals:

1. **One trim SurfaceAppearance package per city kit.**
   - Metropolis: limestone + bronze deco trim sheet.
   - Gotham: weathered brick + iron trim sheet.
   - Kahndaq: sandstone + timber trim sheet.
   Building meshes UV-map onto it in Blender. Swapping the package updates the whole city.
2. **Unique 1:1 maps only for landmarks:** Daily Planet globe, Superman statue, Sphinx, Bat-Signal, Watchtower core.
3. **Emissive masks for windows, signs and screens** instead of Neon parts. Starting values: EmissiveStrength 1 to 2 for signs, 0.5 to 1 for windows, tinted (never pure white). Check against the bloom threshold ([42](42%20Bloom%20without%20blinding.md)). Emissive doesn't light the surroundings; pair key signs with a shadowless SurfaceLight if spill is wanted.
4. **Overlay tint variants:** one awning or flag texture with an alpha mask, tinted per quadrant for district identity (subtle palette rules, [34](34%20Palette%20limits%20and%20accent%20rules%20per%20map.md)).
5. **Texture sizes:** 1024 for trims and landmarks, 512 for props, and smaller roughness and metalness maps where nobody can tell the difference. Mobile memory is the constraint.
6. **Moderation:** every ColorMap containing letters (signs, posters, Daily Planet text) is checked against the banned-text rules before upload.
7. **Import hygiene:** after import, delete MeshPart.TextureID where a SurfaceAppearance is applied, and confirm repeated meshes share one MeshId.

## Failure checklist
- [ ] Every building mesh carrying its own unique texture set (memory and draw-call bloat).
- [ ] Grime baked into a shared trim, so the repeat shows.
- [ ] Emissive set so high it clamps to white.
- [ ] Neon parts used where an emissive mask would do.
- [ ] Imported TextureIDs left alongside SurfaceAppearances.
- [ ] Sign texture text not moderation-checked.

## Sources (what was read)
- Roblox, [SurfaceAppearance API](https://create.roblox.com/docs/reference/engine/classes/SurfaceAppearance): properties including the emissive ones, AlphaMode, ResampleMode, TexturePackContent.
- Roblox, [MaterialVariant API](https://create.roblox.com/docs/reference/engine/classes/MaterialVariant): emissive properties.
- Roblox, [Materialize the world (Mystery of Duvall Drive)](https://create.roblox.com/docs/resources/the-mystery-of-duvall-drive/materialize-the-world): read the trim maps, tinting, texture sizes and import-texture bloat sections.
- Roblox, [Develop polished assets](https://create.roblox.com/docs/tutorials/curriculums/environmental-art/develop-polished-assets) (trim sheet rules) and [Assemble an asset library](https://create.roblox.com/docs/tutorials/curriculums/environmental-art/assemble-an-asset-library) (SurfaceAppearance packages).
- Roblox, [Improve performance](https://create.roblox.com/docs/performance-optimization/improve): instancing conditions.
- Vault: [Metropolis](../../SMASH%20Maps/Metropolis.md), [Rules](../../../99%20Vault%20Administration/Rules/INDEX.md).

## Evidence limits
- The emissive strength values are starting guesses.
- How SMASH meshes currently carry textures (TextureID vs SurfaceAppearance) wasn't audited.

## Next exercise
Read-only audit in Studio: count MeshParts per map that have both a TextureID and a SurfaceAppearance, and count unique SurfaceAppearance texture sets.

Related: [48 MaterialVariants overrides and Material Generator](48%20MaterialVariants%20overrides%20and%20Material%20Generator.md) · [51 Draw calls and instancing](51%20Draw%20calls%20and%20instancing%20for%20map%20kits.md) · [61 Packages as the map asset backbone](61%20Packages%20as%20the%20map%20asset%20backbone.md) · [INDEX](INDEX.md)
