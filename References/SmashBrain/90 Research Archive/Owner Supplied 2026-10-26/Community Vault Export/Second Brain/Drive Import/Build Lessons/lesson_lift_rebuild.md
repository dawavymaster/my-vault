> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - lesson
  - topic-building-parts
source: "Google Drive folder 'aihivemind' (AI Inbox), imported 2026-10-23, scrubbed"
---
# Lesson: rebuilding the scripted elevators with Blender

Back to [[Drive Import Home]] · see [[lesson_upgrade_scripted_models]] · [[lesson_blender_furniture_set]] · hsp_lobby (not imported)

- **Result:** `Chambers/ChamberN/LiftModel` = one Blender mesh set per chamber (mine-headframe tower, corrugated shed, sheave wheel on A-frames, steel car with rivets, folded brass scissor gate, dial, bench, rails, caged bulb, control panel). 18 meshes, 64k tris.
- **Built in chamber-local coords in Blender** with `L(x,y,z) -> (x, -z, y)`, so Blender numbers = Roblox chamber-relative numbers (door at local +Z). Placement: `lookAt(pivot, pivot + pivot.ZVector) * markerBase:Inverse()`.
- **Keeping the game working:**
  - The script finds `Zone` via the **CollectionService tag "ChamberZone"** (its Parent = chamber model), plus `Sign`, `ExitPoint`, `InsidePoint`. Those stay untouched.
  - Old visuals → Transparency 1. Car walls/floor/bench/columns stay as **invisible colliders**, and the new meshes don't collide. The original values are saved in attributes `OrigT` / `OrigCollide` so the swap can be reverted.
  - The new model sits **inside** each chamber, so `shakeCage` (`PivotTo`) moves it.
- **Triangle budget trap:** 392 rivet spheres at 16×8 = 92k tris in one material. **Decimate destroys tiny separate parts** (collapsed them to 37 faces). Fix: swap each rivet mesh for a 6×3 sphere before joining → 13.5k. Rule: many small repeated bits → build them low-poly from the start.
- **CorrodedMetal** on big flat undersides reads bright orange at night. Plain Metal for big panels, rust only as trim.
- **Window focus:** with computer use, clicking the Studio taskbar icon needs a "File Explorer" (click-tier) grant. Key presses then fail while Explorer is frontmost, so click the Studio title bar first.

## Brain links
Skills: [[skill_modeling_blender]]
Related: [[f_constraints_doors_elevators]] · [[e_blender_fbx_export_roblox]] · [[f_modular_kit_trim_sheets]] · [[e_mesh_import_fidelity_lod]] · [[e_layered_clothing_cages]] · [[e_surface_appearance_pbr_maps]]
