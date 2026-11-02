---
title: Blender pipeline
tags: [workflow, blender]
date: 2026-10-10
---
# Blender pipeline

All models (props, buildings, cutscene effects, armor, animation) are built with Blender 4.4 scripts under `RobloxGames\Blender\`, one folder per job (`Gotham182`, `Metro186`, `HoJ187`, `Ult188`, `Cine189`...).

## Headless command
```
"C:/Program Files/Blender Foundation/Blender 4.4/blender.exe" -b --factory-startup --python <script.py> -- <args>
```
- Helper agents use headless Blender only. They never use the live Blender MCP and never touch Studio.
- Shared helpers: `Blender/props_lib.py` (lathe, tube, box, bevel, displace, solidify, join, export), plus per-job kits such as `Gotham182/Buildings/bld_common.py`, `Metro186/Facades/fx_common.py`, `Metro186/Props/pr_common.py`.

## Axes and units
- 1 Blender unit = 1 stud. R6 character about 5 studs; storey about 12 studs.
- Blender X = Roblox X, Blender Y = -Roblox Z, Blender Z = Roblox Y.
- Map pieces export in world position; standalone props have their origin at the base centre.

## Conventions
- Object names carry a job prefix: `M186_`, `M188_MR_`, `H187_`, `C189_<Hero>_<Element>`, `Atrocitus188_...`. Studio imports each object as its own MeshPart, and code finds them by name, so names must not change.
- Split objects by material (one texture per MeshPart), e.g. `M186_Lamp_A_Bronze`, `M186_Lamp_A_Glass`.
- Under 10k triangles per object; hero landmarks up to 20k.
- Principled BSDF with one image texture (512 or 1024 px, baked) or a flat colour.
- Export FBX with embedded textures: `path_mode='COPY'`, `embed_textures=True`, `axis_forward='-Z'`, `axis_up='Y'`, mesh only.
- Ship a manifest (object, size, tris, intended Roblox material) and, for maps, a collision JSON (visual meshes are CanCollide false).
- Render 2–3 Eevee previews, look at them, iterate and self-grade.

## Tools in `Metro186/tools`
| Script | Job |
|---|---|
| `fbx_truth.py` (also `truth_one.py`, `truth_ult.py`) | Writes `import/truth.json`: each object's true centre and size in Roblox axes |
| `merge_fbx.py` | Merges many FBX files into one so Studio imports them in one go |
| `split_fbx.py` | Splits a big FBX into chunks of N objects |
| `strip_tex.py` | Removes embedded textures and records which texture each object used |
| `mats.py` | Builds the material and colour table from builder manifests |

Related: [Importing into Studio](../../13%20Tools%20and%20Plugins/Production%20Guides/Importing%20into%20Studio.md), [Helper agents](../../14%20Studio%20Production/Workflows/Helper%20agents.md), [Workflows](../../14%20Studio%20Production/Workflows/INDEX.md)

## Roblox renders single-sided (2026-10-11)
Blender shows both sides of faces; Roblox culls backfaces, so flipped normals or open single-sided sheets vanish (Kahndaq196 had see-through wall runs and floating battlements). Before exporting, recalc normals outward and render previews with `material.use_backface_culling = True` from inside and outside.

## Terrain voxel offset (2026-10-11)
With WriteVoxels at resolution 4 and cells starting at Y -8, a flat fill to occupancy height h renders its surface about 2 studs higher than h (h=0.9 gives a surface just under Y 3). Calibrate with a screenshot; terrain raycasts can return stale heights right after a write.

## Liveliness pass for clips (2026-10-13, owner: animations felt stiff)
Every clip script runs `lively.apply(L.eval_action(...), FPS)` (`Blender/Anim178/lively.py`): ~12% exaggeration away from the first pose (spins/flips untouched), per-joint damped springs (neck and arms looser so they drag, overlap, overshoot and settle; Root height bouncier for weight), lead-compensated so contacts stay on the server beats, first frame untouched and last 6 frames eased back onto the keyed end. Design clips with anticipation (counter-move), squash/stretch, arcs and slow-in toward impacts; the pass adds the follow-through.

## "B:/ cannot find the drive" popup (2026-10-25)
In Git Bash, `cmd //c start "" /b ...` turns `/b` into the path `B:/`. Windows then shows an error popup "B:/ The system cannot find the drive specified" on the owner's screen at every Blender launch (Blender still runs). Use `MSYS_NO_PATHCONV=1 cmd /c start "" /b /wait /affinity FFFF0000 "<blender.exe>" -b --factory-startup --python "<script>" -- <args>`, or put the `start` line inside a `.cmd` file and run `cmd //c file.cmd`. Never put a bare `/b` on a Git Bash command line.
