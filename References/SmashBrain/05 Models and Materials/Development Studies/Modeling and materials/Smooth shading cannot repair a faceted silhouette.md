---
title: "Smooth shading cannot repair a faceted silhouette"
tags: [development, art, modeling-and-materials]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Smooth shading cannot repair a faceted silhouette

Blender custom normals affect shading, while mesh geometry determines the actual outline. [Normal-editing tools](https://docs.blender.org/manual/en/latest/modeling/meshes/editing/mesh/normals.html).

The owner's rejection of faceted curved models requires two separate SMASH checks: contour smoothness and surface shading. A jar can have smooth highlights yet reveal a polygonal rim against the sky. Adding subdivision everywhere may fix that rim while wasting geometry on an unseen flat base. Allocate segments where the silhouette bends and where the closest approved camera will expose the shape.

Review organic forms with a flat dark material against a contrasting background before judging textures. Rotate the object slowly and inspect the rim, shoulders, leaf clusters and protruding details. Then apply neutral lighting to inspect highlight flow. This separates inadequate topology from incorrect normal handling. Architectural corners should remain intentionally crisp where the real object has a hard edge, rather than becoming uniformly melted.

The failure case is a Kahndaq planter that looks rounded in a small preview but shows angular foliage when the gameplay camera approaches. Another is a smooth jar body with a visibly polygonal opening. For future validation, capture the intended nearest view, ordinary gameplay view and a grazing silhouette view after export. Compare source and imported contours at the same screen size. Record the smallest visible feature that justifies extra geometry. A model passes because its actual target views are clean, not because a smoothing checkbox was enabled or an arbitrary subdivision level was used.

Related: [Discipline index](INDEX.md) · [Bevel width and weighted normals as separate choices](Bevel%20width%20and%20weighted%20normals%20as%20separate%20choices.md) · [Distance simplification that protects the silhouette](Distance%20simplification%20that%20protects%20the%20silhouette.md) · [Asset acceptance when documentation and previews disagree](Asset%20acceptance%20when%20documentation%20and%20previews%20disagree.md)

## Sources and evidence scope

- [Blender Manual - Editing Normals](https://docs.blender.org/manual/en/latest/modeling/meshes/editing/mesh/normals.html)
