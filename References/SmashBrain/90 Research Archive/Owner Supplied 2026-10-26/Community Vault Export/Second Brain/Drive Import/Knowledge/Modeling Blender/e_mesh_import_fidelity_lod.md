> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-modeling-blender
source: "Google Drive folder 'aihivemind' (brain/modeling_blender), imported 2026-10-23, scrubbed"
---
# Mesh Import, Render Fidelity and Collision Fidelity
Skills: [[skill_modeling_blender]] (+ [[skill_optimization]], [[skill_physics]])
Source: `roblox-docs/modeling/meshes`, `roblox-docs/modeling/model-objects`, `roblox-docs/physics/collisions`
- 3D Importer: preview pane, file tree with per-object warnings; check scale (Blender-Scale-Examples: default 100x vs expected 1x) and "Use Imported Pivot".
- `RenderFidelity`: Automatic (LOD by distance), Precise (always full), Performance (lowest). Use Automatic for most props.
- Model LevelOfDetail / StreamingMesh: far models become imposters (simple meshes); slim vs original vs imposter look.
- `CollisionFidelity`: Box (cheapest, a cube), Hull (convex wrap), Default (several hulls), PreciseConvexDecomposition (closest, most costly).
- Rule: decorative or unreachable props = Box or `CanCollide=false`; walkable stairs/rocks = Default or Precise.
- `DoubleSided` on MeshPart renders backfaces (thin planes, shelf panels) - otherwise one-sided planes vanish from behind.
- Texture streaming loads lower-res textures first; big maps look blurry briefly but save memory.
- Mesh limits: keep triangles low (<10k per mesh typical), one material per MeshPart, UVs inside 0-1.
- HSP: trees = Hull or Box trunks, leaves CanCollide off; cabin walls Box.
Related: [[e_surface_appearance_pbr_maps]] · [[lesson_mesh_clone_on_many]] · [[lesson_blender_to_studio_import]]
Used in: blender_setup (not imported) · hsp_ranger_maple_model (not imported) · [[lesson_blender_furniture_set]] · [[lesson_lift_rebuild]] · [[lesson_parts_vs_blender]] · [[lesson_roblox_blender_plugin]]
Linked from: [[e_assemblies_constraints_collisions]] · [[i_mesh_texture_specs]] · [[m_roblox_file_formats_conversion]]
