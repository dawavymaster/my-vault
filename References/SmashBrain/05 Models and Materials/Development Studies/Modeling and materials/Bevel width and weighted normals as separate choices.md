---
title: "Bevel width and weighted normals as separate choices"
tags: [development, art, modeling-and-materials]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Bevel width and weighted normals as separate choices

Blender's bevel shading options and Weighted Normal modifier can influence highlight continuity. [Bevel documentation](https://docs.blender.org/manual/it/5.0/modeling/modifiers/generate/bevel.html) and [weighted normals](https://docs.blender.org/manual/en/5.2/modeling/modifiers/normals/weighted_normal.html).

A SMASH architectural edge needs both a believable physical width and controlled shading. Weighted normals can help broad panels read flat, but they do not create a bevel silhouette. Conversely, a wide bevel can make a stone block look inflated even if its highlights are attractive. Decide the edge's material and viewing distance before choosing its geometry.

Use a small library of edge profiles for a map kit: chipped stone, manufactured metal and worn plaster should not share one indiscriminate bevel treatment. Keep the profile subtle enough that neighboring modules join coherently. Inspect corners where several bevels meet, because those intersections often reveal pinching or unexpected small faces that disappear in a frontal render.

The failure case is a supposedly flat metal panel showing a swollen highlight across its center, or a building corner with an oversized rounded edge that weakens the art-deco silhouette. For future validation, rotate a broad neutral light around the object and compare the source, modifier-evaluated and imported versions. Temporarily disable custom normals to understand their contribution. Check the actual nearest gameplay view and cinematic view before adding more segments. Record modifier order and export handling with the asset so later topology edits do not silently change the shading contract. The goal is a consistent material impression, not maximum smoothness on every surface.

Related: [Discipline index](INDEX.md) · [Smooth shading cannot repair a faceted silhouette](Smooth%20shading%20cannot%20repair%20a%20faceted%20silhouette.md) · [Triangulation as a controlled export decision](Triangulation%20as%20a%20controlled%20export%20decision.md) · [Modular joins without shading or texture discontinuities](Modular%20joins%20without%20shading%20or%20texture%20discontinuities.md)

## Sources and evidence scope

- [Blender Manual 5.0 - Bevel Modifier](https://docs.blender.org/manual/it/5.0/modeling/modifiers/generate/bevel.html)
- [Blender Manual 5.2 - Weighted Normal Modifier](https://docs.blender.org/manual/en/5.2/modeling/modifiers/normals/weighted_normal.html)
