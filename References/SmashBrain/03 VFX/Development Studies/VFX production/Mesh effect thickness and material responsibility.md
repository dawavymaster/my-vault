---
title: "Mesh effect thickness and material responsibility"
tags: [development, art, vfx-production]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Mesh effect thickness and material responsibility

Roblox PBR maps alter surface appearance without changing mesh geometry. [Official material distinction](https://create.roblox.com/docs/art/modeling/surface-appearance).

A SMASH mesh effect needs enough geometric structure to survive its intended views. A curved slash can look solid from its showcase camera yet disappear or reveal an empty back when viewed from the other side. Decide whether the piece is a thin ribbon, a shell or a solid volume, then build and inspect that intention explicitly. Texture shading cannot supply missing silhouette thickness.

Separate the mesh's structural shape from its luminous edge and internal texture. Use the geometry to establish depth and the material to explain energy variation. Avoid sculpting every bright streak into dense geometry if the streak does not affect the silhouette. Conversely, do not paint a deep notch that should visibly break the outline. The owner's smooth curved-model preference applies to the effect's visible contour as well as to props.

The failure case is a rotating energy ring with faceted edges or a visible open seam during a cinematic close-up. Another is a richly shaded surface that appears flat once its glow is reduced. For future validation, inspect front, back and grazing views with neutral lighting and backface visibility checked. Then add the intended material and animation. Review scale extremes because a small effect enlarged for a G cinematic can reveal construction flaws hidden at gameplay size. Preserve a simple diagnostic material so topology and shading problems remain distinguishable.

Related: [Discipline index](INDEX.md) · [Assigning one visual responsibility to each effect layer](Assigning%20one%20visual%20responsibility%20to%20each%20effect%20layer.md) · [Lighting responses for Gotham and Metropolis effects](Lighting%20responses%20for%20Gotham%20and%20Metropolis%20effects.md) · [Ground effects on slopes and broken surfaces](Ground%20effects%20on%20slopes%20and%20broken%20surfaces.md)

## Sources and evidence scope

- [Roblox - PBR textures](https://create.roblox.com/docs/art/modeling/surface-appearance)
