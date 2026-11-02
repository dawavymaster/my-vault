---
title: Training Grounds
tags: [maps, training-grounds, t315]
date: 2026-10-20
---
# Training Grounds (T315)

A practice map reached through a portal in the [Hall of Justice Lobby](Hall%20of%20Justice%20Lobby.md) (Hall of Legends wing).

**Owner request (2026-10-20):** "Make it look exactly 1:1 (not blocky tho) of this map im showing you. Take your time, use blender and figma, no z-fighting, it is imperative you use obsidian vault."

The three references are in `Blender/Training315/ref/`. The brief is `Blender/Training315/BRIEF.md`.

## Style
The reference layout and objects are rebuilt as realistic stylised models (no voxel look):
- **Brick:** real geometric bricks with mortar on all inner wall faces, the wall tops and the cover walls.
- **Concrete:** pale concrete pillars.
- **Wood:** bevelled honey planks, a bark-log palisade on the ledge, slatted crates.
- **Ground and canyon:**
  - golden sand;
  - a stepped, stratified limestone canyon;
  - a grey stone dome behind the back;
  - tiered pines, bushes, a few leafy trees and grass tufts.
- **Mood:** golden hour under a pink-lilac sky.

The palette is listed in BRIEF.md.

## Layout
Roblox world coordinates. Origin O = (6000, 0, 0) and the sand top is Y 3. Local x = X − 6000.

| Element | Placement |
|---|---|
| Yard | X 5934..6066, Z −48..48. Walls 1.5 thick to Y 13. Pillars 2.4 × 2.4 to Y 14.5 |
| Stall | x −50.6..−7 and 7..34.6, z −48..−36.5. The roof slopes from Y 12.2 to about 10.3 |
| Gate | x −4.87..4.87 in the back wall. Header to Y 17.05 |
| Shed | x 36..56, z −48..−38 |
| Ledge | x −52.3..36.3, z −31.35..−28.65, top Y 5.5 |
| Cover walls | (−20, 8) +6°, (4, 4) −8°, (24, −2) +5° |
| Crate pile | 14 crates centred on (−34, 18), with the lantern on top |
| Towers | (−54, −60) and (40, −62). Platform Y 24.35, ladder on the +X face |
| Canyon | Inner face about 29–43 studs outside the walls. Stacked bevelled limestone blocks, heights 40–92, lowered to about 26–35 on the west-south-west side under the low golden-hour sun |

- **Spawn:** (6000, 3, 36), facing −Z.
- **Exit portal:** (6000, 3, 46), ry 180.
- **Dummies:** (5992, 3, 20), (6014, 3, 16), (6034, 3, 22).

Everything is in `out/anchors.json`, including the spotlight positions and directions and the sun vector.

### Lobby portal
- `T315_Portal.fbx`: origin at the base centre; the front faces +Z at ry 0. 12.4 wide × 14 tall.
- The Hall of Legends north wall face is really at **Z 444.5**, not 430: the wings were shifted +23 in hoj_int.py.
- Place the portal at **(92.5, 6, 445.65), ry 0**. Its back then sits 0.1 clear of the baseboard, and its top (Y 20) stays under the "HALL OF LEGENDS" plaque (bottom Y 22).
- The opening is an empty recess for the integrator's energy surface.

## Files (`Blender/Training315/`)

| Path | What it holds |
|---|---|
| `scripts/` | `tex_gen.py` (PBR maps), `t315.py` (helpers), `build_map.py`, `build_portal.py`, `render.py`, `truth.py`, `skybox.py` |
| `out/` | `T315_Map_{Walls,Yard,Stall,Props,Towers,Cliffs,Foliage}.fbx`, or the two bundles `T315_Bundle_A_Compound.fbx` (44 MB) + `T315_Bundle_B_Canyon.fbx` (28 MB) |
| `out/` | `T315_Portal.fbx`, `truth.json`, `collision.json`, `anchors.json`, `manifest.json`, `portal_manifest.json`, `zfight_report.json` |
| `out/` | Previews, `RECEIPTS.md`, `SELF_GRADE.md` |
| `tex/` | The PBR maps |
| `tex/sky/` | The six Roblox skybox faces |
| `figma/` | The Figma exports (sign and sky). Figma file "Training Grounds 315 flat art": https://www.figma.com/design/YKIrbnwsmsQ1KMTuyocvxl |

- **Size:** about 377k map triangles in 76 objects (each under 10k, or under 20k for the cliffs), plus 2.9k for the portal (polish pass 2).
- **Alpha:** only `T315_Grass_Cards` needs alpha cutout (SurfaceAppearance AlphaMode Transparency).
- **Z-fight:** ZFIGHT 0 and NEAR 0 on every FBX, on a merge of all of them, and on the portal against the H187 Legends meshes.

## Notes
- The import is not yet done. Apply truth.json and the per-mesh 180° yaw ([Importing into Studio](../../13%20Tools%20and%20Plugins/Production%20Guides/Importing%20into%20Studio.md)).
- The remaining visual gaps against the references are listed in `out/SELF_GRADE.md`: cliff faces paler than the ref, the sun-side canyon lowered below 40, and clouds that arc near the top of the sky.

Related: [Maps](INDEX.md), [Hall of Justice Lobby](Hall%20of%20Justice%20Lobby.md), [Blender pipeline](../../05%20Models%20and%20Materials/Production%20Guides/Blender%20pipeline.md)

- 2026-10-20, polish pass 2 (lead review):
  - Cliffs rebuilt as bevelled stratum blocks.
  - Low west-south-west sun (about 21°).
  - `#3E7F33` tiered spruces and broadleaf trees.
  - Messy crate heap.
  - Sturdier towers with a plank deck and a hip roof.
  - Crisp Figma clouds.
  - Bricks on the outer face of the back wall.
  - Z-fight still 0/0.
