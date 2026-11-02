> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, roblox-dev, source/dataset]
source: "https://huggingface.co/datasets/FreedomIntelligence/BlendNet"
---
# Dataset - BlendNet

**Source:** https://huggingface.co/datasets/FreedomIntelligence/BlendNet

## What it is
12k text-to-Blender-Python (bpy) samples (2k human-annotated, 10k by GPT-4o) used to train **BlenderLLM** (CUHK-Shenzhen, arXiv 2412.14203). Apache-2.0. Card/metadata only; data not downloaded.

## Key concepts and lessons
- Idea: describe an object in words, a model writes a bpy script that builds it.
- Useful if you want an AI to script simple props for Blender, which you then export to Roblox.
- Primitive-based CAD-style shapes, not detailed art.

## APIs and patterns
- bpy.ops.mesh.primitive_cube_add
- bpy object transforms

## Snippet (written for this vault, not copied)
```lua
import bpy
bpy.ops.mesh.primitive_cube_add(size=2, location=(0, 0, 1))
```

## Skills
- Skill - Blender and Model Making
- Skill - AI-Assisted Dev

## Related
- [[Dataset - blenderllm-v2 polyhaven]]
- [[Dataset - 3DCodeVerse]]

## In my existing vault
- Importing 3D Models from Blender

Back to Second Brain Home
