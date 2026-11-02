> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-modeling-blender
source: "Google Drive folder 'aihivemind' (brain/modeling_blender), imported 2026-10-23, scrubbed"
---
# Roblox File Formats and Engine Conversion
Skills: [[skill_modeling_blender]] (+ [[skill_studio_workflow]] · [[skill_map_building]])
Source: `MaximumADHD/Rbx2Source (README, Geometry/Mesh.cs)`, `SentientTurtle/RBXLX2VMF (README)`, `MaximumADHD/Roblox-Plugins (VMFImporter)`, `lisphm/A-Chassis (Units.luau)`
- Place/model files: `.rbxl/.rbxm` binary (compact, default), `.rbxlx/.rbxmx` XML (readable, diffable, easy for external tools). Save as XML when a tool must parse the map.
- `.mesh` format versions: v1.00/1.01 text (v1.00 vertices at half scale), v2 binary, v3 adds LODs (LOD face ranges), v4/v5 add skinning (bones, name table, 4 bone ids + 4 weights per vertex). Vertex size > 36 bytes means vertex colors present.
- Scale: 1 stud = 0.28 m (physics units); Source maps use ~15 Hammer units per stud. Mass: 1 RMU = 21.952 kg.
- Rbx2Source: rebuilds an avatar (R6/R15 assemblers) + accessories into a Source model with textures composited. Layered clothing breaks it; plan rigid accessories for exports.
- RBXLX2VMF: Parts -> brushes (cylinder/truss become boxes, spheres become displacements); meshes and terrain NOT converted. Optional merge of identical adjacent parts = fewer brushes (slow on big maps). Tag detail models with a StringValue `func_detail`.
- Reverse path: VMFImporter plugin builds Parts from Source brushes via plane/winding clipping.
- Lesson: part-built geometry is the most portable between engines; MeshParts and Terrain lock you in.
- Use the Roblox-File-Format C# lib or rbx-dom (Rojo) to read/write files programmatically instead of hand parsing.
Related: [[e_mesh_import_fidelity_lod]] · [[e_blender_fbx_export_roblox]] · [[lesson_parts_vs_blender]]
