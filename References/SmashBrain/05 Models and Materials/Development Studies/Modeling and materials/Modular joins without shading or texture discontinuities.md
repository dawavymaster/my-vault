---
title: "Modular joins without shading or texture discontinuities"
tags: [development, art, modeling-and-materials]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Modular joins without shading or texture discontinuities

Blender UV operations control projection and island layout, while custom normals influence surface shading. [UV tools](https://docs.blender.org/manual/en/5.0/modeling/meshes/editing/uv.html) and [normal tools](https://docs.blender.org/manual/en/latest/modeling/meshes/editing/mesh/normals.html).

A SMASH modular kit should be reviewed as an assembled wall, street or roof rather than as isolated attractive pieces. Matching dimensions does not guarantee a seamless join. Different texture scales, reversed material direction, mismatched bevel widths or independent normal treatment can expose every module boundary. Some boundaries should remain visible as construction joints; others should disappear into a continuous surface.

Create a small assembly containing straight runs, corners, height changes and an opening. Place repeated pieces in more than one orientation to reveal assumptions hidden in the source asset. Keep texture direction consistent where the material has grain or courses. Use deliberate trim at transitions that cannot be made seamless naturally, instead of endlessly adjusting vertices to conceal a structurally sensible joint.

The failure case is a continuous stone wall with a bright seam at every segment, or pavement whose texture scale changes after a corner. Another is a mirrored module reversing a sign or wear pattern. For future validation, inspect the assembly under grazing light and from normal gameplay height, then repeat after import. Compare silhouettes and dimensions with the pivot contract. Record which edges are legal connection points and which require a cap or corner piece. This makes the kit reusable without turning every map assembly into a new round of ad hoc fixes.

Related: [Discipline index](INDEX.md) · [Bevel width and weighted normals as separate choices](Bevel%20width%20and%20weighted%20normals%20as%20separate%20choices.md) · [Atlas grouping and material splits as a production tradeoff](Atlas%20grouping%20and%20material%20splits%20as%20a%20production%20tradeoff.md) · [Pivots and true dimensions through the importer](Pivots%20and%20true%20dimensions%20through%20the%20importer.md)

## Sources and evidence scope

- [Blender Manual 5.0 - UV Operators](https://docs.blender.org/manual/en/5.0/modeling/meshes/editing/uv.html)
- [Blender Manual - Editing Normals](https://docs.blender.org/manual/en/latest/modeling/meshes/editing/mesh/normals.html)
