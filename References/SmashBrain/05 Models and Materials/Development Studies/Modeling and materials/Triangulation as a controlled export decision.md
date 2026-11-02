---
title: "Triangulation as a controlled export decision"
tags: [development, art, modeling-and-materials]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Triangulation as a controlled export decision

Blender's Triangulate modifier offers different ways to split quads and larger faces. [Official triangulation options](https://docs.blender.org/manual/nl/5.0/modeling/modifiers/generate/triangulate.html).

SMASH models should not leave important surface interpretation to an unexamined conversion step. A nonplanar quad or large concave face can shade or deform differently depending on its internal diagonals. Preserve an editable source mesh, then make the export topology explicit for surfaces where the diagonal affects a highlight, deformation or baked normal map.

Inspect especially long thin faces, curved panels, cloth folds and areas around openings. A clean wireframe is useful only if it corresponds to the intended surface. Triangulation should support the shape rather than produce needle-like triangles simply to satisfy a count. If normal maps were baked against one topology, compare the final exported topology before assuming the bake remains valid.

The failure case is a shoulder plate with a diagonal shading seam that appears only in Studio, or a hanging cloth surface that folds differently after conversion. Another is a large floor polygon whose hidden triangles intersect a nearby detail. For future validation, reimport the export into a clean scene and compare wireframe, silhouette and a rotating-light test. Note the first area where shading diverges. If changing triangulation fixes the defect, preserve that choice in the export copy and document the reason. Do not destructively triangulate every authoring asset merely because the final renderer uses triangles; retain the structure needed for future modeling edits.

Related: [Discipline index](INDEX.md) · [Separating reversed faces from broken custom normals](Separating%20reversed%20faces%20from%20broken%20custom%20normals.md) · [Bevel width and weighted normals as separate choices](Bevel%20width%20and%20weighted%20normals%20as%20separate%20choices.md) · [Bake cages that avoid detail from neighboring surfaces](Bake%20cages%20that%20avoid%20detail%20from%20neighboring%20surfaces.md)

## Sources and evidence scope

- [Blender Manual 5.0 - Triangulate Modifier](https://docs.blender.org/manual/nl/5.0/modeling/modifiers/generate/triangulate.html)
