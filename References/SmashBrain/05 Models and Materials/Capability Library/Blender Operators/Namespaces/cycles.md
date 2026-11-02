---
title: "Blender operators — cycles"
date: 2026-10-17
tags: [index, blender-operators]
evidence: imported-unreviewed
implementation: false
---

# cycles operators

Related: [Operator archive](../INDEX.md) · [Method and limitations](../METHOD.md)

These are registered names grouped by their actual `bpy.ops` namespace. Namespace membership does not establish required editor context or permission to execute.

## Documented operation cards

| Call | Installed description |
| --- | --- |
| [bpy.ops.cycles.denoise_animation](../Operators/cycles/denoise_animation.md) | Denoise rendered animation sequence using current scene and view layer settings. Requires denoising data passes and output to OpenEXR multilayer files |
| [bpy.ops.cycles.merge_images](../Operators/cycles/merge_images.md) | Combine OpenEXR multi-layer images rendered with different sample ranges into one image with reduced noise |
| [bpy.ops.cycles.use_shading_nodes](../Operators/cycles/use_shading_nodes.md) | Enable nodes on a material, world or light |
