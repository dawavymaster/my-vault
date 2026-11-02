---
title: Egyptian Village
tags: [maps, egypt, destructible]
---
# Egyptian Village (SUNFALL VILLAGE)

In-game description: "Rooftop duels / sandstone alleys / the Great Pyramids".

## Concept and style
A late-afternoon desert village of sandstone alleys and rooftops, with the Great Pyramids in the background.

## Placement and size
- Workspace model `EgyptianVillage`, with `MapOffset` (-6000, 0, 0).
- Bounding box: centre (-6000, 92, 0), size 2048 x 256 x 2048. Most of that is landscape and background.
- `ArenaCenter` (-6000, 4, 0), `ArenaRadius` 143.
- `WorldVersion` 83. 1660 parts live, 1756 as authored.

## Layout
| Folder | BaseParts |
|---|---|
| Buildings | 992 |
| CoverAndDetails | 419 |
| CourtyardAlcoves083 (Model) | 120 |
| Landscape | 69 |
| Background | 36 |
| NavigationMarkers | 20 |
| Spawns | 4 |

- 8 buildings have two exits (`TwoExitBuildings`).
- 4 stair flights give roof access (`RoofAccessFlights`).

## Spawns
Spawn coordinates are map-local. World position = map-local + MapOffset.

| Spawn | Map-local | World |
|---|---|---|
| ArenaSpawn1 | (-112, 5, -112) | (-6112, 5, -112) |
| ArenaSpawn2 | (112, 5, 112) | (-5888, 5, 112) |
| ArenaSpawn3 | (112, 5, -112) | (-5888, 5, -112) |
| ArenaSpawn4 | (-112, 5, 112) | (-6112, 5, 112) |

The boundary is the circle of radius 143 around `ArenaCenter`.

## Lighting attributes
- ClockTime 16.4.
- AmbientTint (0.58, 0.51, 0.42): warm.
- FogTint (0.86, 0.72, 0.54): sandy haze.

## Materials
Sandstone 840, Wood 188, SmoothPlastic 126, CeramicTiles 120, Fabric 112, WoodPlanks 100, Grass 96.

## Destruction and loading
- 252 destructible pieces.
- Matches play on the placed copy. After the match, `resetDirty188` in UniverseRounds swaps it for a pristine clone.
- The lobby diorama `Diorama_EgyptianVillage` stands at (100.5, 6.8, 531). See [Hall of Justice anchors](Hall%20of%20Justice%20anchors.md).

## Notes for future work
There is no Blender source folder for this map; it was built in Studio.

Related: [Map placement and loading](Map%20placement%20and%20loading.md), [Safehouse](Safehouse.md), [Maps](INDEX.md)

## 2026-10-11: rework into KAHNDAQ (in progress)
Owner: completely rework the map with Blender + Figma as **Kahndaq** (Black Adam's nation), keeping the walled-square layout idea with pyramids behind, adding a large Sphinx, big dunes and rock formations, gold in the palette, and Egypt-themed ground detail (carpets, metal pans, gold coins, jewellery) like the litter on other maps. Maximum detail, textured buildings, reviewed by subagents.
- Job folder `Blender/Kahndaq195/` with `BRIEF.md` and `LAYOUT.md`. Builders: Ground, Monument (Black Adam statue), Temple (pylon gate, hypostyle hall, colossi, obelisks), Buildings (16 houses + perimeter wall), Backdrop (pyramids, Sphinx, dunes, rocks), Props (stalls, palms, braziers, ground detail), FlatArt (Figma textures).
- Code constraints kept: model name `EgyptianVillage`, `Spawns` folder, `MapOffset` (-6000,0,0), playable |x|,|z| < 154 (UniverseRounds escape limit), Border191 barrier.
- References: [Kahndaq references](../../91%20Shared%20References/Reference%20Collections/INDEX.md)

### Install notes (2026-10-11)
- Pipeline: `Blender/Kahndaq195/import/` holds the final FBX, `k_truth.py` (truth.json), `k_data.py` (k195_data.json: materials, collision, prop layout), `k_heightmap.py` (k195_dunes.json for Terrain). Studio reads them over the 8194 file server.
- Studio layout: `EgyptianVillage.Kahndaq195` with folders Ground, Monument, Buildings, Temple, Backdrop, GroundDetail, Props, Collision (invisible boxes, visuals CanCollide off). Prop meshes library: ServerStorage.K195_PropLibrary.
- Dunes are Roblox smooth Terrain (Sand) outside |coord| 146, 2.2 high under the wall, up to ~250 tall. Great Sphinx mirrored to (460,0) facing west because the sun is west at ClockTime 16.4.
- Spawns map-local (-118,5,-96), (118,5,118), (118,5,-96), (-118,5,118). Border191 walls at ±153.5.
- Flames animated by StarterPlayerScripts.KahndaqFire195 (flicker/sway, embers).
- Owner direction after first look: smooth sculpted only, sphinx centrepiece (no Black Adam statue), gritty sandy muted palette, little gold. See [Owner preferences](../../99%20Vault%20Administration/Rules/Owner%20preferences.md).
- 2026-10-11 owner: "make the map a bit bigger". Whole Kahndaq install scaled **1.2x** about the map origin (attribute `K195Scale`=1.2). Blender sources stay in unscaled map-local coords; the integrator multiplies positions, sizes, collision and prop offsets by 1.2. Playable square now about ±177, wall ±178-183, Border191 walls ±184 (372 long, ceiling 374), UniverseRounds escape edge for EgyptianVillage 186 (backup UniverseRounds_pre195), ArenaRadius 172, terrain heightmap sampled at x/1.2 and heights x1.2 out to ±1520, flat 2.6 under the wall.

## 2026-10-11: KAHNDAQ 196, complete redo
Owner: "I just want a complete redo and makeover of the map, a completely new one, with the exact new things I asked for." The Kahndaq195 build (currently installed in Studio, scaled 1.2x) is superseded and will be replaced.
- Job folder `Blender/Kahndaq196/` with a new `BRIEF.md` (gritty, dirty, sandy; very little colour and gold; calm ground; smooth sculpted only; sphinx centrepiece, no Black Adam statue; Egypt ground litter with few coins/jewellery; animated fire; no Z-fighting; bigger) and `LAYOUT.md` (native playable ±176, wall at 180, spawns (±150,3,150) and (±150,3,-118), sphinx plaza r44, ruined temple north, west/east quarters, shaded souk street, market square SW, well courtyard SE, closed south gate).
- Builders: Ground, Sphinx, Temple, BuildingsWest, BuildingsEast, Perimeter (wall, south gate, souk shades), Props, FlatArt (Figma, muted textures), Backdrop (pyramids, rock spires, ruins; dunes stay Roblox Terrain from its `terrain_h.py`). Reviews before install.

- 2026-10-11: Fixed missing arena bots by including Terrain in ArenaBotService spawn-floor raycasts. Queued Kahndaq FFA verified five live moving bots. Removed training dummy on this map.
