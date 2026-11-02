---
title: Tileable textures and MaterialVariants
tags: [research, claude-campaign, track-o, texturing, tiling, materialvariant, environment]
date: 2026-10-25
---
# Tileable textures and MaterialVariants

## Purpose
Cover large arena surfaces (floors, walls, ground) with tiling materials that don't show repetition, using Roblox's MaterialVariant system.

## Mechanism
A tileable texture repeats on both axes with no visible seam. Roblox's curriculum gives the rules: no seams; spread elements evenly so no single feature (a big rock, a dirt patch) draws the eye to the repetition; up to 1024 px, with cost rising as size approaches it. Even technically seamless textures show repetition if one element is too distinctive; fix with organic tiling options or decal overlays.

**MaterialVariant**: a custom material that overrides a built-in material's visuals while inheriting its physics (friction, density, footstep sounds). Created in the Material Manager; name with a `_MV` suffix; set **Studs Per Tile** and **Pattern** (regular or organic). Parts and meshes can use any number of variants per part; terrain can only use overrides of the 22 built-in materials. Duvall Drive overrode about ten terrain materials to get wet, muddy, puddled ground.

**Repetition breakers**: grunge decals or textures overlaid on walls (modular guide), tint variation through `Color`, Studs Per Tile changes between areas, and scattering props.

Polycount's Value correction technique helps when building tiles from photos: equalise lighting variation in the lightness channel (high-pass) so the tile doesn't have bright and dark halves.

## Application to Smash Universe
- Walkable sand in Kahndaq is Terrain (owner, 2026-10-11). Override the Sand and Sandstone terrain materials with variants that match the arena's palette: dusty, low contrast, slight drift patterns.
- Large walls: built-in or variant materials, with the trim sheet on edges and openings ([Trim sheets for SMASH maps](38%20Trim%20sheets%20for%20SMASH%20maps.md)).
- Use Organic pattern for natural surfaces, Regular for bricks and tiles.
- Owner wants visible clutter (coins, rags, jewellery) on the ground: those props double as repetition breakers.
- Keep variant colour ranges inside the arena palette; the 2026-10-11 Kahndaq feedback asked for a mostly uniform, dusty paving with wear, not many colours.

## Failure checklist
- [ ] A distinctive feature in a tile repeating across the arena.
- [ ] Seam visible at tile edges.
- [ ] Variant made but not set as override for terrain.
- [ ] Studs Per Tile so small the pattern buzzes at distance.
- [ ] Too many different floor materials (patchwork; owner rejected).

## Sources
- [official] Roblox, Develop polished assets (tileable textures), https://create.roblox.com/docs/tutorials/curriculums/environmental-art/develop-polished-assets. Read.
- [official] Roblox, Materialize the world (material variants, overrides, 22-material limit), https://create.roblox.com/docs/resources/the-mystery-of-duvall-drive/materialize-the-world. Read in full.
- [official] Roblox, Assemble modular environments (reduce visible repetition), https://create.roblox.com/docs/tutorials/use-case-tutorials/modeling/assemble-modular-environments. Read.
- [official] Roblox, Materials (Studs Per Tile, Pattern), https://create.roblox.com/docs/parts/materials. Read the relevant lines.
- [community wiki] Polycount, Value correction, http://wiki.polycount.com/wiki/Value_correction. Read.
- [vault] Owner preferences 2026-10-11 Kahndaq notes. Read.

## Evidence limits
No SMASH variants were inspected for this note. Track N (arena art) may cover arena-specific material direction in more depth.

## Next exercise
List which MaterialVariants exist in the current place (read-only script in a future session) and compare against this note.

Related: [Track O index](INDEX.md) · [Trim sheets for SMASH maps](38%20Trim%20sheets%20for%20SMASH%20maps.md) · [TextureID SurfaceAppearance or MaterialVariant](05%20TextureID%20SurfaceAppearance%20or%20MaterialVariant.md) · [Recipe - modular building kit](56%20Recipe%20-%20modular%20building%20kit.md)
