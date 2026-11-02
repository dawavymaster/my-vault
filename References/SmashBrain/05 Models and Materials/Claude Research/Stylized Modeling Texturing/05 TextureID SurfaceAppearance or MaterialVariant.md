---
title: TextureID, SurfaceAppearance or MaterialVariant
tags: [research, claude-campaign, track-o, roblox, materials, decision]
date: 2026-10-25
---
# TextureID, SurfaceAppearance or MaterialVariant

## Purpose
A decision rule for how to colour an imported mesh. There are four routes, and choosing the wrong one wastes memory or loses the look.

## Mechanism
1. **Plain colour + built-in Material** (`MeshPart.Color`, `Material = SmoothPlastic/Metal/...`). No texture memory. Built-in materials use far less memory than custom textures, and Roblox recommends them wherever they fit the art.
2. **TextureID**: one colour image mapped by the mesh's UVs. Lighting and roughness come from the base Material. Cheapest custom look.
3. **SurfaceAppearance**: colour plus normal, roughness, metalness and emissive maps on UVs. Full control, most memory. Can be packaged and shared across meshes as a material library (Beyond the Dark used packaged `_SA` nodes this way).
4. **MaterialVariant** (`_MV` suffix by convention): redefines the textures of a built-in material, tiled in studs rather than mapped by UVs, while inheriting its physical behaviour (friction, density, footstep sounds). Works on parts, meshes and terrain. Terrain can only use it through overrides of the 22 built-in materials.

If a mesh has both a SurfaceAppearance and a MaterialVariant, the SurfaceAppearance controls the look and the MaterialVariant still supplies physical properties.

A trap: when several imported meshes carry the same embedded base texture, each import can upload a new copy of that image, which bloats texture memory. The Duvall Drive team deletes the TextureID on meshes that use a shared packaged SurfaceAppearance.

## Application to Smash Universe
| Asset | Route | Reason |
|---|---|---|
| Skin pieces in flat comic colours (belt, boots, cuffs) | Colour + SmoothPlastic, or TextureID | Matches printed Figma clothing; lantern method wants flat comic reads |
| Hero props with painted detail (Mjolnir wraps, shield scratches) | TextureID (hand-painted, light baked in) | One map carries the look; see [Baking light into the colour map](34%20Baking%20light%20into%20the%20colour%20map.md) |
| Metal props where reflections matter in cutscene close-ups | SurfaceAppearance (colour + roughness + metal) | Roughness variation sells metal |
| Arena walls, floors, stone, sand | MaterialVariant or built-in material, terrain for walkable sand | Tiling, physical sounds; the owner wants organic floor blending (2026-10-11) |
| Arena trims and modular pieces | Shared packaged SurfaceAppearance on a trim sheet | One set of maps over many meshes |
| Neon accents on non-Green-Lantern props | Emissive mask, not Neon parts | Controlled glow, no bloom spill; see [Emissive masks versus Neon](43%20Emissive%20masks%20versus%20Neon.md) |

## Failure checklist
- [ ] A 1024 texture on a prop that is a single flat colour.
- [ ] Ten imports of the same crate, each with its own uploaded texture copy.
- [ ] A MaterialVariant used where a UV-mapped look was needed, so the pattern slides across the mesh.
- [ ] SurfaceAppearance used on a Part (no UVs, no effect).
- [ ] The base Material forgotten under a TextureID, so the prop is shiny plastic when it should be matte.

## Sources
- [official] Roblox, Design for performance, https://create.roblox.com/docs/performance-optimization/design. Read: built-in materials cheaper than textures; packages prevent duplicate IDs.
- [official] Roblox, Meshes, https://create.roblox.com/docs/parts/meshes. Read: TextureID, SurfaceAppearance, MaterialVariant interaction.
- [official] Roblox, Materialize the world (Duvall Drive), https://create.roblox.com/docs/resources/the-mystery-of-duvall-drive/materialize-the-world. Read in full: three-way split, `_MV` naming, overrides, 22-material terrain limit, duplicate-texture warning.
- [official] Roblox, Beyond the Dark building architecture, https://create.roblox.com/docs/resources/beyond-the-dark/building-architecture. Read: packaged SurfaceAppearance material library.

## Evidence limits
Memory costs per route were not measured in SMASH. The table is a proposal from documentation.

## Next exercise
Pick one existing arena, list every unique texture asset ID in it with a read-only script in a future Studio session, and find duplicates of the same image.

Related: [Track O index](INDEX.md) · [SurfaceAppearance maps and alpha modes](04%20SurfaceAppearance%20maps%20and%20alpha%20modes.md) · [Texture streaming memory and duplicate IDs](06%20Texture%20streaming%20memory%20and%20duplicate%20IDs.md) · [Tileable textures and MaterialVariants](39%20Tileable%20textures%20and%20MaterialVariants.md)
