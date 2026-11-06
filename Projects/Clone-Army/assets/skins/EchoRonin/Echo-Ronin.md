---
title: "Echo Ronin (clone skin)"
created: "2026-11-06"
type: reference
status: draft
asset_status: exported
source: blender
tri_count: 9722
texture_resolution: 256
rigged: true
roblox_asset_id: ""
up: "[[Blender-Roblox-Pipeline-MOC]]"
related:
  - "[[Projects/Clone-Army/README]]"
  - "[[Exporting FBX vs GLB]]"
  - "[[Modeling Characters for R15 and Custom Rigs]]"
tags:
  - asset
  - 3d
  - clone-army
  - skin
  - vfx
---

# Echo Ronin (clone skin)

## TL;DR
- A +1 Clone Army skin: an ink-indigo lacquered ronin with a white mask, gold visor slits, a gold crescent crest and two vermilion scarf tails. Every clone wears it. File: `EchoRonin.glb` (0.9 MB), 5 clips: `Idle` (loop, 4 s), `Run` (loop, 0.67 s), `Spawn` (1.5 s), `PlusOne` (2.1 s), `Merge` (1.8 s).
- Budget: 9,722 tris in total (body 6,116, ghost 2,404, other VFX about 1,200), under the ≤10k character cap. One skin with 33 joints, 4 influences per vertex. 3 materials, each a 256 px or smaller texture.
- VFX are meshes on `VFX_*` bones, because a GLB cannot carry ParticleEmitters: a ground rune ring, a spawn pillar, a shockwave, a "+" sigil, orbiting shards with comet tails, a chest-core flare, a visor flare and a gold ghost clone. Hidden parts sit at a bone scale of about 0 in the clips.
- **Roblox caveat:** Studio animations ignore bone scale, so after import the hidden VFX MeshParts stay visible. A script must toggle `EchoRonin_VFX_*` Transparency per clip, or emitters can replace them. Not yet imported or checked in Studio.
- Rebuild (headless, deterministic): `blender -b --factory-startup -P Projects/Clone-Army/tools/build_echo_ronin.py -- Projects/Clone-Army/assets/skins/EchoRonin`, then `preview_glb.py` re-imports the GLB and renders `previews/`.

## Design brief
Filled from [[02 Skin design brief template]] and adapted from SMASH's R6 rules to a 3D GLB skin.

| Field | Decision |
|---|---|
| Fantasy | A masked ronin who prints a copy of themself every second |
| Primary read (64 px) | dark body, white mask with glowing eye band, gold V crest, red scarf tails |
| Secondary (200 px) | chest "+" core, layered shoulder pads, red bracers, tassets |
| Tertiary (close-up) | gold trims, shin glow lines, cheek marks, belt buckle "+" |
| Value plan | dark body and legs, mid lacquer plates, light mask and crest high up (the palette ramp darkens toward the feet) |
| Palette | indigo `#2D3A7E` · vermilion `#E2432A` (matches the hub torii) · gold `#EDBB4C`/glow `#FFC531`, plus ink `#1B1F3D` and bone `#F1EADB` neutrals |
| Glow | only on the visor, chest core, forearm and shin seams, each with a dark surround ([[21 Glow metallic and special suits]]). No text: the "+" is a shape, not a glyph |

## Rig and export
- Route B, R15-compatible ([[Modeling Characters for R15 and Custom Rigs]]): R15 bone names at the measured pivots; `Root` → `HumanoidRootNode` → `LowerTorso` …
- Every bone points +Z, and local X is the creature's right, so the rest frames are zero rotation in Roblox. `Scarf_*` (2 × 4) and `VFX_*` (8) are extra leaf bones, never inserted between R15 joints.
- 1 unit = 1 stud. The skin faces -Y with its soles on Z = 0. A grounding pass in the bake keeps the lowest foot, knee or hand on the floor every frame.
- GLB export settings follow [[Exporting FBX vs GLB]] §3: Actions mode, all armature actions, reset pose bones, sample every frame, and Optimize Animation Size off. Every bone is keyed in every clip, so there are no partial-clip channels.

## Validation (2026-11-06)
- `EchoRonin.report.json` holds what was parsed back from the GLB: 1 skin, 9 skinned meshes, joint names, tris per mesh, and 5 animations with 99 channels each.
- Round-trip: `preview_glb.py` imports the GLB into an empty scene and renders `previews/hero.jpg`, `turnaround.jpg` and one strip per clip. All 5 clips play on the imported rig.
- IK residuals for the posed hands: 0.03–0.10 studs.

## Import Notes
- Studio 3D Importer: Scale Unit Stud. GLB needs no extra scale. Expect the 180° turn about Y ([[Exporting FBX vs GLB]] §2).
- Textures: `textures/` holds the palette Color, Emissive, ORM, VFX and Ghost maps. The body maps go to a `SurfaceAppearance` (ORM: G = roughness, B = metal).
- Merge-tier scale (1×–8×) is still applied by the game. `Merge` only plays a 1.3× power pulse.
