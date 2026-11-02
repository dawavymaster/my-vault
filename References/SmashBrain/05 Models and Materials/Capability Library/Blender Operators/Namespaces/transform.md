---
title: "Blender operators — transform"
date: 2026-10-17
tags: [index, blender-operators]
evidence: imported-unreviewed
implementation: false
---

# transform operators

Related: [Operator archive](../INDEX.md) · [Method and limitations](../METHOD.md)

These are registered names grouped by their actual `bpy.ops` namespace. Namespace membership does not establish required editor context or permission to execute.

## Documented operation cards

| Call | Installed description |
| --- | --- |
| [bpy.ops.transform.bbone_resize](../Operators/transform/bbone_resize.md) | Scale selected bendy bones display size |
| [bpy.ops.transform.bend](../Operators/transform/bend.md) | Bend selected items between the 3D cursor and the mouse |
| [bpy.ops.transform.create_orientation](../Operators/transform/create_orientation.md) | Create transformation orientation from selection |
| [bpy.ops.transform.edge_bevelweight](../Operators/transform/edge_bevelweight.md) | Change the bevel weight of edges |
| [bpy.ops.transform.edge_crease](../Operators/transform/edge_crease.md) | Change the crease of edges |
| [bpy.ops.transform.edge_slide](../Operators/transform/edge_slide.md) | Slide an edge loop along a mesh |
| [bpy.ops.transform.from_gizmo](../Operators/transform/from_gizmo.md) | Transform selected items by mode type |
| [bpy.ops.transform.mirror](../Operators/transform/mirror.md) | Mirror selected items around one or more axes |
| [bpy.ops.transform.push_pull](../Operators/transform/push_pull.md) | Push/Pull selected items |
| [bpy.ops.transform.resize](../Operators/transform/resize.md) | Scale (resize) selected items |
| [bpy.ops.transform.rotate](../Operators/transform/rotate.md) | Rotate selected items |
| [bpy.ops.transform.rotate_normal](../Operators/transform/rotate_normal.md) | Rotate split normal of selected items |
| [bpy.ops.transform.seq_slide](../Operators/transform/seq_slide.md) | Slide a sequence strip in time |
| [bpy.ops.transform.shear](../Operators/transform/shear.md) | Shear selected items along the given axis |
| [bpy.ops.transform.shrink_fatten](../Operators/transform/shrink_fatten.md) | Shrink/fatten selected vertices along normals |
| [bpy.ops.transform.skin_resize](../Operators/transform/skin_resize.md) | Scale selected vertices' skin radii |
| [bpy.ops.transform.tilt](../Operators/transform/tilt.md) | Tilt selected control vertices of 3D curve |
| [bpy.ops.transform.tosphere](../Operators/transform/tosphere.md) | Move selected items outward in a spherical shape around geometric center |
| [bpy.ops.transform.trackball](../Operators/transform/trackball.md) | Trackball style rotation of selected items |
| [bpy.ops.transform.transform](../Operators/transform/transform.md) | Transform selected items by mode type |
| [bpy.ops.transform.translate](../Operators/transform/translate.md) | Move selected items |
| [bpy.ops.transform.vert_crease](../Operators/transform/vert_crease.md) | Change the crease of vertices |
| [bpy.ops.transform.vert_slide](../Operators/transform/vert_slide.md) | Slide a vertex along a mesh |
| [bpy.ops.transform.vertex_random](../Operators/transform/vertex_random.md) | Randomize vertices |
| [bpy.ops.transform.vertex_warp](../Operators/transform/vertex_warp.md) | Warp vertices around the cursor |

## Sparse or excluded operations

These genuine names remain searchable here and in the raw snapshot; they did not receive standalone cards.

| Call | Description | Reason |
| --- | --- | --- |
| `bpy.ops.transform.delete_orientation` | Delete transformation orientation | Sparse description below four words and no parameter description at least four words; namespace row only. |
| `bpy.ops.transform.select_orientation` | Select transformation orientation | Sparse description below four words and no parameter description at least four words; namespace row only. |
