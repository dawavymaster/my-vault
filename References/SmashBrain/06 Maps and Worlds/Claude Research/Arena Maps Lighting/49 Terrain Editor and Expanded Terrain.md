---
title: Terrain Editor and Expanded Terrain
tags: [roblox, terrain, tools, materials, research, track-n]
date: 2026-10-25
---
# Terrain Editor and Expanded Terrain

## Purpose
Know the current Roblox terrain toolset, including Expanded Terrain with up to 62 custom terrain materials, and where terrain fits in SMASH: dunes, cliffs, backdrop hills and arena-edge filler around the Blender meshes.

## Mechanism (own words)
**Voxels**
- Terrain is made of 4×4×4-stud voxels, each with one material.

**Terrain Editor tools**
- *Create:*
  - **Generate** makes procedural terrain from biome choices.
  - **Import** builds terrain from a heightmap (1 pixel = 4 studs, up to 4096×4096, JPG or PNG) plus an optional colormap. Colormap colours must match the material key with hard edges; anti-aliased pixels map to the wrong materials.
  - Height comes from the selection box's Y size: black sits half the box below centre, white half above.
- *Edit:* Select, Transform (live edit, Shift and Ctrl scaling), Fill and Replace, Sea Level (create or evaporate water).
- *Brushes:* Draw, Sculpt (with strength), Smooth, Flatten (raise, lower or both), Paint. Sphere, box or cylinder shapes, 1 to 64 studs.
- *Scripting:* `FillBlock`, `FillBall`, `FillCylinder`, `FillRegion`, `FillWedge`.

**Appearance**
- Water has colour and motion properties; some only show in playtest unless editor quality is set high.
- `Terrain.Decoration` adds animated grass, with `GrassLength` from 0.1 to 1 and sway from global wind (slowed by Reduce Motion).
- `MaterialColors` recolours each built-in material.

**Expanded Terrain** (Workspace property, off by default, needs a place restart)
- Enables up to **62 custom terrain materials**, each a base material plus colour plus an optional MaterialVariant. Several shades of grass, say, can coexist.
- Managed in the Terrain Materials Manager.
- Deleting a used material turns its terrain bright purple.
- Limitations:
  - custom physics on variants are not respected yet;
  - Team Create editing can cause meshing bugs;
  - heightmap and colormap imports behave differently.

## Application to Smash Universe
SMASH uses terrain today for Kahndaq dunes (smooth Sand terrain outside |coord| 146, from Blender `terrain_h.py` heightmaps), and the Batcave and Training Grounds use canyon and cave shells.

**Rules (proposal):**
1. **Terrain for backdrop and edge, meshes for the fight band.** Terrain is fast and cheap for dunes, cliffs and hills beyond the barrier and under its foot (no void, note 10). Fight-band floors stay mesh or part based for exact metrics and readability.
2. **Heightmap pipeline:** Blender exports a 16-bit greyscale heightmap. Studio Import uses a selection box whose Y size is the height range. Record the box centre and size in the map note so it can be re-imported exactly.
3. **Expanded Terrain decision:**
   - Pro: Kahndaq could have three sand shades plus rock and dry grass without global overrides that also hit Metropolis or the lobby.
   - Con: it's a place-wide backend switch needing a restart, imports behave differently, and Team Create bugs are possible.
   - Since all SMASH maps share one place, this needs owner approval and a backup.
   - Test in a copy first.
4. **Seams:** where terrain meets meshes, bury the terrain edge under the mesh by at least 1 voxel (4 studs) and hide joins with rocks or rubble ([Terrain-to-mesh joins in dusty Kahndaq streets](../../../14%20Studio%20Production/Knowledge/Development/World%20design/Terrain-to-mesh%20joins%20in%20dusty%20Kahndaq%20streets.md)).
5. **Grass decoration:** only on maps where grass belongs (a future Themyscira). It's off by default and costs performance. Never rely on grass for gameplay cues.
6. **Water:** a Themyscira sea or Gotham harbour can use terrain water beyond the barrier with Sea Level. Keep the water colour matched to the haze so the horizon doesn't look like a void.

## Failure checklist
- [ ] Expanded Terrain toggled in the live place without a backup or approval.
- [ ] A colormap with anti-aliased edges, giving speckled wrong materials.
- [ ] Terrain edges visible at mesh joins.
- [ ] Terrain used for fight floors where exact heights matter.
- [ ] Heightmap import parameters not recorded.
- [ ] Bright purple terrain after deleting a used custom material.

## Sources (what was read)
- Roblox, [Environmental terrain](https://create.roblox.com/docs/parts/terrain): voxels, tools, heightmaps, water, grass, scripting.
- Roblox, [Custom terrain materials](https://create.roblox.com/docs/parts/custom-terrain-materials): read in full (Expanded Terrain, 62 materials, limitations).
- Roblox, [Create an environment with terrain (core curriculum)](https://create.roblox.com/docs/tutorials/curriculums/core/building/create-an-environment-with-terrain): downloaded, skimmed.
- Vault: [Egyptian Village](../../SMASH%20Maps/Egyptian%20Village.md) (dunes as terrain from a heightmap script).

## Evidence limits
- Expanded Terrain availability and its interaction with existing SMASH terrain weren't tested.
- When the feature was released wasn't confirmed.

## Next exercise
In a copy of the place, enable Expanded Terrain and re-check the Kahndaq dunes and Batcave shell for visual differences. Screenshot before and after.

Related: [48 MaterialVariants](48%20MaterialVariants%20overrides%20and%20Material%20Generator.md) · [41 Dynamic clouds and global wind](41%20Dynamic%20clouds%20and%20global%20wind.md) · [60 Studio building tools for maps](60%20Studio%20building%20tools%20for%20maps.md) · [INDEX](INDEX.md)
