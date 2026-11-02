---
title: "Separating reversed faces from broken custom normals"
tags: [development, art, modeling-and-materials]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Separating reversed faces from broken custom normals

Blender distinguishes face orientation from custom split normals; its Face Orientation overlay can reveal reversed faces. [Official normal tools](https://docs.blender.org/manual/en/latest/modeling/meshes/editing/mesh/normals.html).

A missing surface and an oddly shaded surface are different SMASH defects. First determine whether the face exists and points in the intended direction. Then inspect custom normals, smoothing boundaries and material behavior. Recalculating orientation is not a universal reset for every shading problem, and forcing double-sided display can hide a construction error rather than repair it.

The vault's Kahndaq history makes backface inspection especially important. Look under awnings, inside jars, behind cloth folds and beneath architectural trim. These areas may be invisible in the source showcase but exposed by a low gameplay camera or cinematic orbit. A surface intended as a solid object should have an explicit thickness strategy instead of relying on the preview's permissive display.

The failure case is a roof that looks correct from above but vanishes from the street, or a wall with a dark triangular patch caused by custom normal data rather than a reversed face. For future validation, use a diagnostic material, face-orientation overlay and backface culling separately. Compare each correction in the exported copy. If a mirrored object is involved, inspect transform handling before repeatedly flipping faces. Record whether the fix changed topology, orientation or shading data; that distinction prevents the same issue from returning when the source model is rebuilt or its modifiers are reordered.

Related: [Discipline index](INDEX.md) · [Smooth shading cannot repair a faceted silhouette](Smooth%20shading%20cannot%20repair%20a%20faceted%20silhouette.md) · [Triangulation as a controlled export decision](Triangulation%20as%20a%20controlled%20export%20decision.md) · [Pivots and true dimensions through the importer](Pivots%20and%20true%20dimensions%20through%20the%20importer.md)

## Sources and evidence scope

- [Blender Manual - Editing Normals](https://docs.blender.org/manual/en/latest/modeling/meshes/editing/mesh/normals.html)
