---
title: "Pivots and true dimensions through the importer"
tags: [development, art, modeling-and-materials]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Pivots and true dimensions through the importer

Roblox's importer provides transform and pivot-related settings and an inspectable model hierarchy. [Official importer guide](https://create.roblox.com/docs/studio/importer).

A SMASH prop should arrive with a useful pivot and verified dimensions. The vault already records rescaling and rotation problems, so treat source measurements as an explicit contract. Include a known dimension, a forward marker and the intended placement origin. A model can look correct in isolation while being unusable in a modular kit because its pivot lies far from the snap point.

Choose pivots based on use: a standing prop may use its base, a door its hinge, a rotating display its intended axis, and a modular wall a consistent assembly corner. Avoid relying on the geometric center for every object. Record any conversion between Blender units and game dimensions as data rather than a remembered manual adjustment.

The failure case is a jar placed half underground because its origin was centered, or a monorail segment rotated around a distant scene origin. Another is a correct width but incorrect height from an unintended nonuniform scale. For future validation, import a small representative batch, compare all three dimensions and place copies against known reference markers. Test rotation around the pivot and modular snapping. Inspect the imported hierarchy for extra transforms that can apply scale twice. Keep these checks separate from artistic approval: a beautiful asset with the wrong placement contract should not enter the production kit until its dimensions and orientation are understood.

Related: [Discipline index](INDEX.md) · [Separating reversed faces from broken custom normals](Separating%20reversed%20faces%20from%20broken%20custom%20normals.md) · [Collision proxies that respect visible openings](Collision%20proxies%20that%20respect%20visible%20openings.md) · [Modular joins without shading or texture discontinuities](Modular%20joins%20without%20shading%20or%20texture%20discontinuities.md)

## Sources and evidence scope

- [Roblox - Importer](https://create.roblox.com/docs/studio/importer)

<!-- development:bridge -->
## Cross-discipline consequence

[A minimal animation round-trip witness scene](../../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/A%20minimal%20animation%20round-trip%20witness%20scene.md) — A witness action exposes scale, pivot and orientation differences across the import boundary.
<!-- /development:bridge -->
