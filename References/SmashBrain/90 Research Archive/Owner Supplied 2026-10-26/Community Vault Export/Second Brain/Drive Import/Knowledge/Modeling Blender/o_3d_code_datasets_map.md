> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-modeling-blender
source: "Google Drive folder 'aihivemind' (brain/modeling_blender), imported 2026-10-23, scrubbed"
---
# 3D Code Datasets Map (where to find bpy examples and models)
Skills: [[skill_modeling_blender]] (+ [[skill_education_tutorials]])
Source: HF `FreedomIntelligence/BlendNet`, `ilabai/3dcodeverse`, `LiM-De/blenderllm-v2-polyhaven-dataset`, `InternRobotics/MeshCoderDataset`, github `allenai/objaverse-xl`
- BlendNet: many thousands of instruction -> bpy script pairs, short (15-60 lines), pure primitives + flat materials; good templates for simple props. Category labels are often wrong; scripts sometimes miss imports.
- 3dcodeverse: Infinigen-style "Factory" scripts (plants, animals, trees, tanks), 800-2300 lines with bmesh, geometry nodes, procedural shaders, seeds. Learn helpers (apply_tf, join_objs, solidify), not whole files. Configs: `index` (train, with image+caption) and `default` (split `text`, chat format).
- Poly Haven LLM set: instruction -> script for loading HDRIs, PBR textures and .blend models from a local Poly Haven folder. Paths are one user's machine; pattern only.
- MeshCoderDataset: gated (needs login); skipped.
- Objaverse 1.0: ~800k CC-licensed objects (GLB) on HF `allenai/objaverse`; Objaverse-XL: 10M+ objects from GitHub, Sketchfab, Thingiverse, Smithsonian; Python pkg `objaverse` downloads by uid with annotations (per-object license field).
- Licenses vary per object (CC-BY most, some NC/SA). Only CC-BY / CC0 is safe for a published Roblox game; credit authors.
- Use Objaverse as shape reference or import base, then retopo to low-poly blocky style; raw scans are too heavy for Roblox.
Related: [[o_bpy_primitive_composition]] · [[o_bpy_modifier_recipes]] · [[model_making]]
