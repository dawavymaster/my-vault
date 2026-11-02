---
title: "UV seams chosen for material flow and visibility"
tags: [development, art, modeling-and-materials]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# UV seams chosen for material flow and visibility

Blender unwraps along seams, trading fewer discontinuities against surface distortion. [Official seam guidance](https://docs.blender.org/manual/sr/5.0/modeling/meshes/uv/unwrapping/seams.html).

A SMASH seam plan should follow how the material is seen and understood. Place a jar seam away from its principal presentation side, but also check whether the decorative band or grime streak can cross it coherently. A hidden seam that creates severe stretching on the visible front is not a good trade. Architecture may benefit from seams at real construction joints, where a discontinuity already makes visual sense.

Use a checker pattern and a directional test pattern together. The checker reveals stretch; arrows reveal orientation and material flow. A cloth weave, brushed-metal direction or stone layering can look wrong even when checker squares are evenly sized. Inspect folds and narrow recesses, where an automatic unwrap may allocate too little useful texture area.

The failure case is a carved stripe that jumps at the back seam but becomes visible during a cinematic orbit, or a carpet pattern that stretches around a folded corner. For future validation, rotate the object through its intended views and compare the seam under neutral lighting and the final material. Review the exported texture at lower display resolution, because filtering can reveal a seam absent in the full-resolution source. Document intentional mirrored or overlapping islands separately. A UV layout is a production choice tied to the asset's material and camera use, not just a successfully completed unwrap operation.

Related: [Discipline index](INDEX.md) · [Texel allocation by visible information value](Texel%20allocation%20by%20visible%20information%20value.md) · [UV padding that survives distant views](UV%20padding%20that%20survives%20distant%20views.md) · [Mirrored UVs and asymmetric normal details](Mirrored%20UVs%20and%20asymmetric%20normal%20details.md)

## Sources and evidence scope

- [Blender Manual 5.0 - Seams](https://docs.blender.org/manual/sr/5.0/modeling/meshes/uv/unwrapping/seams.html)
