---
title: "UV padding that survives distant views"
tags: [development, art, modeling-and-materials]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# UV padding that survives distant views

Blender baking supports margins around UV islands to reduce filtering seams. [Official bake-margin guidance](https://docs.blender.org/manual/en/latest/render/cycles/baking.html?highlight=render+baking).

A SMASH texture atlas can look perfect at full resolution yet develop dark borders or neighboring colors as the object recedes. Padding needs to be reviewed at the texture's effective display size, not merely as empty space in the authoring layout. Different material regions packed closely together are especially vulnerable when one is bright and another is dark.

Plan island separation and edge dilation together. Empty transparent pixels are not always a sufficient edge treatment for an opaque surface. Extend the intended edge color or baked data appropriately, while preserving enough separation that adjacent islands do not contaminate one another. Keep normal-map and color-map seams in the same review because an edge can be color-correct but still produce a lighting discontinuity.

The failure case is a gold accent acquiring a dark outline at distance, or a stone seam flashing bright as the camera moves. For future validation, inspect the imported object at several distances and oblique angles, including slow movement across the point where texture detail changes. Compare against a version with more generous padding while keeping all other material settings fixed. Record the visible defect and the tested texture size rather than prescribing one universal pixel margin. A margin suitable for a large close-up atlas may be inadequate after a different reduction, and oversized margins can waste the detail budget on small islands.

Related: [Discipline index](INDEX.md) · [UV seams chosen for material flow and visibility](UV%20seams%20chosen%20for%20material%20flow%20and%20visibility.md) · [Texel allocation by visible information value](Texel%20allocation%20by%20visible%20information%20value.md) · [Mirrored UVs and asymmetric normal details](Mirrored%20UVs%20and%20asymmetric%20normal%20details.md)

## Sources and evidence scope

- [Blender Manual - Render Baking](https://docs.blender.org/manual/en/latest/render/cycles/baking.html?highlight=render+baking)
