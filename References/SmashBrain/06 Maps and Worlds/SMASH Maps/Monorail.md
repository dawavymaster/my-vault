---
title: Monorail
tags: [maps, metropolis, monorail]
---
# Metropolis Monorail (rev 188)

## Route and parts
- A closed loop about 1458 studs long at beam-top Y 48, with 31 deco pylons.
- No pylon stands in a road, within 21 studs of a spawn, or within 80 studs of the roundabout.
- Stations (platform top Y 49, length 66):
  - SIEGEL AVENUE at (2.4, 48, -54).
  - BESSOLO EAST at (183, 48, -1).
- 4 trains, each Nose + Mid + Mid + reversed Nose. The trains are visual only, but heroes can stand on the beam, platforms and roofs.

## Scripts
| Script | Type | Where |
|---|---|---|
| `Monorail188Path` | ModuleScript | ReplicatedStorage |
| `Monorail188Server` | Script | ServerScriptService |
| `Monorail188Client` | LocalScript | StarterPlayerScripts |

- **Server (runs once):**
  - Moves the `M188_MR_*` meshes from `ServerStorage.Monorail188Assets` into `CrossroadsCity.Monorail188.Meshes`.
  - Builds 378 invisible collision boxes.
  - Builds `ReplicatedStorage.Monorail188Cars`.
- **Client:**
  - Clones the trains locally into `CrossroadsCity.Monorail188Trains` and moves them with `BulkMoveTo`.
  - The schedule runs from `GetServerTimeNow`, so every player sees the same trains.
  - Timing: a lap takes 54.2 s, trains run 13.6 s apart and dwell 4 s at each station.
- **Knobs:** TRAINS 4, SPEED 40, ACCEL 8, DWELL 4, VIEW_RANGE 900, PITCH 14.6.
- **MapOffset:** both scripts add `CrossroadsCity`'s `MapOffset`. The client follows changes live. The server applies it only once, so re-run the server after a move.

## Pipeline
In `Blender/Metro186/Monorail188/`, run these in order:
1. `path.py`: the centreline, pylons and clearance check.
2. `make_tex.py`: the textures.
3. `build_monorail.py`: the FBX, collision and manifest.
4. `gen_luau.py`: the Luau scripts.
5. `render.py`: the previews.

The output goes to `import/M188_Monorail.fbx`. Each object's material comes from its name suffix, as listed in `out/manifest.json`.

Related: [Metropolis](Metropolis.md), [Maps](INDEX.md)
