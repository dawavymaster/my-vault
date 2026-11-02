---
title: "Bake cages that avoid detail from neighboring surfaces"
tags: [development, art, modeling-and-materials]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Bake cages that avoid detail from neighboring surfaces

Blender selected-to-active baking supports explicit cages and ray-distance controls. [Official baking workflow](https://docs.blender.org/manual/en/latest/render/cycles/baking.html?highlight=render+baking).

A SMASH high-detail source can transfer the wrong surface detail when the low-detail target sits near several competing surfaces. Fingers, layered armor, narrow architectural trim and folded cloth are common problem regions. A cage should guide the projection toward the intended source rather than merely expand until every missing pixel disappears. Excessive reach can capture the back of a neighboring piece.

Start with a small representative asset section and inspect the projection direction. Separate tightly packed parts for a diagnostic bake if needed, while preserving a record of their intended final arrangement. Keep the cage topology compatible with the target and avoid changing the target after a successful bake without checking the result again. A material preview that looks detailed is not enough; the details must belong to the correct surface.

The failure case is a breastplate receiving the silhouette of a nearby strap as a dark artifact, or a carved pillar projecting details from the opposite side into a recess. For future validation, bake with a simple source-color identifier before the final normal map so wrong-source hits are obvious. Inspect narrow gaps and hard edges at high magnification, then review the actual gameplay distance. Record cage changes by region rather than treating a global extrusion value as a reusable solution. Preserve the high-detail source and cage so future revisions remain reproducible.

Related: [Discipline index](INDEX.md) · [Triangulation as a controlled export decision](Triangulation%20as%20a%20controlled%20export%20decision.md) · [Mirrored UVs and asymmetric normal details](Mirrored%20UVs%20and%20asymmetric%20normal%20details.md) · [Keeping lighting out of the base-color map](Keeping%20lighting%20out%20of%20the%20base-color%20map.md)

## Sources and evidence scope

- [Blender Manual - Render Baking](https://docs.blender.org/manual/en/latest/render/cycles/baking.html?highlight=render+baking)
