---
title: Hall of Justice Lobby
tags: [maps, lobby, hall-of-justice]
---
# Hall of Justice Lobby

## Concept and style
Every player spawns here, picks a hero, shops for skins and queues for matches. The design is the Super Friends / Justice League Unlimited Hall of Justice in clean heroic art deco, by daylight. The owner's brief was "perfection, it must SCREAM HEROES": not flat, not boring, not empty.

Palette: pale stone `#E9E6DF`, cool grey `#C9CDD3`, blue glass `#2A4E86`, gold `#E3B23C`, bronze `#9C6B2E`, with red and blue accents.

## Placement
- Sits at X 0, Z 286..623, directly south of [Metropolis](Metropolis.md).
- It faces north (-Z), straight down Siegel Avenue.
- The plaza top is Y 3 and the hall floor is Y 6.

## Layout (rebuilt bigger on 2026-10-10)
- **Front plaza**: X -90..90, Z 300..385.
  - A star-shaped reflecting pool centred at Z about 340, with gold flame spires and five fountain jets.
  - Lawn strips and lamps.
- **Entrance steps**: Z 385..395.
- **Facade**: the half-dome arch at Z about 395, with "HALL OF JUSTICE" lettering, a glazed arch window and twin central fins. Free-standing pylons at X ±88.
- **Rotunda / Great Hall**: centre (0, 6, 456).
  - Statue plinths sit on a ring of radius 47 and hold 2x-scale statues. DC heroes are on the +X side and Marvel heroes on the -X side.
  - The open centre floor runs out to radius 35.7.
  - A slim deployment centrepiece (radius 5, holo Metropolis on top) stands at the centre, with Lady Justice hanging above it.
- **Round Table chamber**: centred at Z 561 on a tiered floor.
  - An animated holo Earth floats at (0, 11.2, 556), driven by `HoloEarth188`.
  - The spectator desk is at the head of the table (0, 13, 590.4).
- **West wing**: the shop (SkinAtelier). A featured stage, 6 mannequin stands and the counter at (-92.5, 8, 529.4).
- **East wing**: three leaderboards (Top Knockouts, Wins, Credits) at X 107.5, and the map dioramas for CrossroadsCity and EgyptianVillage.

Every coordinate is listed in [Hall of Justice anchors](Hall%20of%20Justice%20anchors.md).

## Spawn and camera
- `LobbySpawn` is at (0, 6, 407), just inside the entrance arch, facing the centre.
- Lobby camera: hold the right mouse button to look around. The character turns to face the way it walks.
- `MenuCamera` is a heroic wide shot from (0, 20, 397.5) with FOV 70. `PreviewCamera` is an exterior shot of the facade and the fountain.

## Lighting
`LobbyLighting188` softens the lighting for players inside the lobby. Gotham's dark override does not apply here.

## Asset folders and pipeline
`Blender/HoJ187/` is built with headless Blender:
- `Exterior/hoj_ext.py` and `Interior/hoj_int.py`. Each writes an FBX, `*_collision.json` and `anchors.json` into its `out/`.
- `FlatArt/` (Figma flat art), `HoloEarth/` (gen_dots.py and HoloEarth188.lua), `pbr.py` (materials).
- `zfight_check.py` and `zfix.py` find and fix overlapping (z-fighting) faces. `check_walk.py` tests that floors are walkable.
- `bak189/` holds the backups from before the Oct 10 rebuild.
- The import copies are in `Blender/Metro186/import/hoj/` (`int_anchors.json`, `ext_anchors.json`, `int_col.json`, `ext_col.json`) plus `hoj_mats.json`.
- FBX objects use the prefix `H187_`, are exported in world position and are split by material. The visual meshes are CanCollide false.

## History
- 2026-10-08: the owner queued the Hall of Justice lobby rework after Metropolis.
- Revision 188: holo Earth, LobbyLighting188, and anchors for the leaderboards, shop and spectator desk.
- 2026-10-10: rebuilt bigger.
  - The rotunda centre moved to Z 456.
  - Plinths moved out to radius 47, with 2x statues.
  - The centre floor was opened up, and the deployment centrepiece was made slim.
  - The Round Table moved to Z 561.
- 2026-10-20 (315):
  - 69 Metropolis `Tree310` filler trees stood inside the lobby plot and clipped through the Hall of Legends walls. They were parked in `ServerStorage.Parked_1019.LobbyTrees315`.
  - `H187_Site_Lawn_01` has a gap beside each wing (about x ±92..119, z 400..443), where the city asphalt showed through as a grey rectangle. It is filled by `HallOfJustice.GroundPatch315` (`LawnPatch_E` / `LawnPatch_W`: the same lawn texture at 8 studs per tile, 0.08 below the lawn top, tucked under the neighbouring pieces, collidable).

## Notes for future work
- Keep the centre floor (r < 35.7) clear, because players queue there.
- The statue roster is in the anchors note. If heroes change, update the DisplaySlot names.

Related: [Hall of Justice anchors](Hall%20of%20Justice%20anchors.md), [Metropolis](Metropolis.md), [Map placement and loading](Map%20placement%20and%20loading.md), [Maps](INDEX.md)
