> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-map-building
source: "Google Drive folder 'aihivemind' (brain/map_building), imported 2026-10-23, scrubbed"
---
# Procedural Tile Maps and Regenerating Areas
Skills: [[skill_map_building]] (+ [[skill_terrain]], [[skill_game_design]])
Source: `Shedletsky/Open-Source-Levels` Zombie Murder - Random Level Gen (LevelGen), Crossroads (Regenerate scripts); `JamieFristrom/dungeonlife` DungeonModule.lua; `mustafakhafaji/mineblox` Chunks/*
- Simplest forest gen (Zombie Murder): grid of 64x64 stud tile models (Grass, Trees, Tower) in storage; for each cell clone one by chance (40% trees, rare tower), `PivotTo(CFrame.new(x*64,0,z*64))`. 10x10 grid = 640 stud map.
- Dungeon Life grows from a start tile: each tile picks a weighted random type (per-floor probabilities), rotates so one opening faces where it came from: `rot = (fromDir - openingDir) * 90`. Queue openings, stop at grid edge or visited cell.
- Walls pass: lookup table keyed by 4 bools (N,W,S,E wall) -> tile name + rotation (NoWalls, OneWall, Corner, Straight, ThreeWalls). Fill outside with BlockWall.
- Place the exit far from start: pick random cell with distance >= gridWidth/2 - 1; if none, regenerate.
- Add spawns after layout based on player count (more heroes -> more random spawns).
- Mineblox (voxel): chunk = 8 blocks, block = 3 studs; height = continentalness - erosion + peaks noise via spline maps, then 3D `math.noise` density with squish so caves form; 2% tree chance per column; data in `buffer` (u8 block ids); generation in parallel Actors; cap chunks rendered per update.
- Crossroads regen: keep `backup = model:Clone()` at start; every RegenerationTime*(1 - rand*0.8) destroy and re-parent a fresh clone with a "Regenerating..." message. Good for breakable cabins/props between rounds.
- HSP: hand-built hub + tile-built outer forest (64 stud tiles: dense pines, clearing, creek, campsite, tower) gives replay value; keep landmarks (ranger station, tower) fixed for navigation.
Related: [[f_greybox_level_layout]] · hsp_forest (not imported) · [[l_buffer_replication_actors]] · [[lesson_raise_terrain]]
