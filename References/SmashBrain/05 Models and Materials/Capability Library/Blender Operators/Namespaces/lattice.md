---
title: "Blender operators — lattice"
date: 2026-10-17
tags: [index, blender-operators]
evidence: imported-unreviewed
implementation: false
---

# lattice operators

Related: [Operator archive](../INDEX.md) · [Method and limitations](../METHOD.md)

These are registered names grouped by their actual `bpy.ops` namespace. Namespace membership does not establish required editor context or permission to execute.

## Documented operation cards

| Call | Installed description |
| --- | --- |
| [bpy.ops.lattice.flip](../Operators/lattice/flip.md) | Mirror all control points without inverting the lattice deform |
| [bpy.ops.lattice.make_regular](../Operators/lattice/make_regular.md) | Set UVW control points a uniform distance apart |
| [bpy.ops.lattice.select_all](../Operators/lattice/select_all.md) | Change selection of all UVW control points |
| [bpy.ops.lattice.select_less](../Operators/lattice/select_less.md) | Deselect vertices at the boundary of each selection region |
| [bpy.ops.lattice.select_mirror](../Operators/lattice/select_mirror.md) | Select mirrored lattice points |
| [bpy.ops.lattice.select_more](../Operators/lattice/select_more.md) | Select vertex directly linked to already selected ones |
| [bpy.ops.lattice.select_random](../Operators/lattice/select_random.md) | Randomly select UVW control points |
| [bpy.ops.lattice.select_ungrouped](../Operators/lattice/select_ungrouped.md) | Select vertices without a group |
