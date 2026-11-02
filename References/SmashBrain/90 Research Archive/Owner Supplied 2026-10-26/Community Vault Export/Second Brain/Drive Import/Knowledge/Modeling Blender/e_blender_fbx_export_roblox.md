> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-modeling-blender
source: "Google Drive folder 'aihivemind' (brain/modeling_blender), imported 2026-10-23, scrubbed"
---
# Blender FBX Export and Rigs for Roblox
Skills: [[skill_modeling_blender]] (+ [[skill_animation]], [[skill_avatar_characters]])
Source: `roblox-docs/modeling/skinned-meshes`, `roblox-docs/animation/importing-custom-3d-rigs`, `roblox-docs/animation/exporting-avatar-animations-from-maya`
- Scene units: Unit System Metric, Unit Scale 0.01 (centimeters) so 1 Blender unit maps sensibly to studs; else model imports 100x big/small.
- FBX export: Path Mode = Copy + embed textures, Scale 1.00 (or 0.01 with "All Local"), Apply Scalings = FBX Units Scale, Forward = -Z, Up = Y, Apply Unit + Use Space Transform ON.
- Armature options: Primary Bone Y, Secondary X, Armature FBX Node Type = Null, Only Deform Bones OFF, Add Leaf Bones OFF.
- Outliner layout: Armature > mesh (with Armature modifier) + cage meshes as siblings; name meshes clearly before export.
- R15 rig hierarchy: HumanoidRootPart > LowerTorso > UpperTorso > arms/head, LowerTorso > legs. Keep bone names exact for avatar compatibility.
- Custom rigs (fish, puffer, bird): any bone tree under a Root bone works; import with Rig General settings, animate in Animation Editor.
- Viewport: Bone display Octahedral + In Front to see bones through mesh; weight paint brush Weight 1, Radius ~29px, Blend Add.
- Face skin tone: head texture uses transparency where skin color should show (beige/brown/pink test tones).
- Maya: bake animation (Start/End/Step 1), FBX Binary 2020, Export Selection; import via Animation Editor > Import > From FBX Animation.
Related: [[e_layered_clothing_cages]] · [[lesson_blender_to_studio_import]] · blender_setup (not imported)
Used in: [[lesson_ellipsoid_hair]] · [[lesson_hair_shape_matches_head]] · [[lesson_lift_rebuild]] · [[lesson_parts_vs_blender]]
Linked from: [[e_animation_editor_curves_ik]] · [[e_animation_graph_nodes]] · [[i_mesh_texture_specs]] · [[m_roblox_file_formats_conversion]] · [[o_bpy_materials_and_roblox_export]]
