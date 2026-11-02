---
title: Reusable part libraries and kitbashing
tags: [research, claude-campaign, track-o, modeling, library, automation, reuse]
date: 2026-10-25
---
# Reusable part libraries and kitbashing

## Purpose
Build SMASH assets faster and more consistently from a library of tested parts and functions, while avoiding the generic "kitbash" look the owner and Track E warn against.

## Mechanism
Kitbashing means assembling new models from reusable pieces. Studios use it for speed and consistency: Beyond the Dark built a space station from a handful of modular palette pieces; Rodrigues (80.lv) reused chain links; Shedu reused rocks and textures. The risk is visual sameness and pieces that don't match the target style, most obviously when generic sci-fi greebles are stuck on a classic comic prop.

SMASH already has a code library: `Blender/props_lib.py` with primitives and operations (`lathe`, `tube`, `torus`, `uv_sphere`, `box`, `outline_extrude`, `loft_rhombus`, `radial_copies`, `bevel`, `hard`, `weighted`, `smooth`, `decimate`, `remesh`, `solidify`, `displace`, `join`, `tri_count`, `export`), plus per-job kits (`Skins327/_lib/kit.py`, `Metro186/Props/pr_common.py`, `Gotham182/Buildings/bld_common.py`). These are procedural kitbash parts: shape generators rather than meshes.

## Application to Smash Universe
**Library rules**
1. **Reuse functions, not finished meshes**, for hero props. A `lathe()` call with a new profile gives a unique hammer handle; copying another hero's handle mesh gives sameness.
2. **Reuse finished meshes** for arena clutter and modular pieces, where repetition is the point and batching saves draw calls.
3. **Promote, don't fork.** When a job writes a good helper (for example the shield `sweep()` and `sh_piece()` in Skins327), move it into a shared module with a docstring instead of copying it into the next job. The Blender folder has many near-duplicate `kit.py` files; consolidation is a real gap.
4. **Name parts by role**: `rivet_round_16`, `strap_leather_flat`, `rim_rolled`, so a prompt can ask for them by name.
5. **Test each helper** with a tiny self-check (expected triangle count, closed mesh) when it is promoted.

**Proposed shared parts for hero props**: rolled rim (sweep along a closed curve), strap with buckle, rivet (16 segments), leather wrap (spiral band on a cylinder), gem with bezel, chain link, rounded-plate emblem from a 2D outline, lantern cage bars.

**Style guard**: every kitbashed part must match the hero's shape language ([Shape language for hero props](20%20Shape%20language%20for%20hero%20props.md)). If a part needs explaining ("it's a tech greeble"), remove it.

## Failure checklist
- [ ] Copied a helper into a new job instead of importing the shared one.
- [ ] Reused another hero's finished hero-prop mesh.
- [ ] Greebles or panels that don't exist in the reference.
- [ ] Helper changed in place and broke an older job that imports it (no version note).
- [ ] No triangle count printed by the helper.

## Sources
- [official] Roblox, Beyond the Dark building architecture, https://create.roblox.com/docs/resources/beyond-the-dark/building-architecture. Read: a handful of modular pieces, keep pieces simple.
- [lead] 80.lv interviews (Rodrigues reused chain links; Shedu reused rocks and textures). URLs in note 67. Read via fetch.
- [vault] Blender/props_lib.py function list (489 lines), Skins327/_lib directory, E 18 (kitbash AI-look tell). Read.

## Evidence limits
The duplication of kit files was observed by listing folders; their contents were not diffed.

## Next exercise
Diff the various `kit.py` files under `Blender/` and list functions that appear in three or more jobs; propose them for `Blender/Common/`.

Related: [Track O index](INDEX.md) · [Blender Python asset build skeleton](68%20Blender%20Python%20asset%20build%20skeleton.md) · [Shape language for hero props](20%20Shape%20language%20for%20hero%20props.md) · [Recipe - modular building kit](56%20Recipe%20-%20modular%20building%20kit.md)
