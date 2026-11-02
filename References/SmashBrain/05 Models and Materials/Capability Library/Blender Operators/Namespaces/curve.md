---
title: "Blender operators — curve"
date: 2026-10-17
tags: [index, blender-operators]
evidence: imported-unreviewed
implementation: false
---

# curve operators

Related: [Operator archive](../INDEX.md) · [Method and limitations](../METHOD.md)

These are registered names grouped by their actual `bpy.ops` namespace. Namespace membership does not establish required editor context or permission to execute.

## Documented operation cards

| Call | Installed description |
| --- | --- |
| [bpy.ops.curve.cyclic_toggle](../Operators/curve/cyclic_toggle.md) | Make active spline closed/opened loop |
| [bpy.ops.curve.de_select_first](../Operators/curve/de_select_first.md) | (De)select first of visible part of each NURBS |
| [bpy.ops.curve.de_select_last](../Operators/curve/de_select_last.md) | (De)select last of visible part of each NURBS |
| [bpy.ops.curve.delete](../Operators/curve/delete.md) | Delete selected control points or segments |
| [bpy.ops.curve.dissolve_verts](../Operators/curve/dissolve_verts.md) | Delete selected control points, correcting surrounding handles |
| [bpy.ops.curve.draw](../Operators/curve/draw.md) | Draw a freehand spline |
| [bpy.ops.curve.duplicate](../Operators/curve/duplicate.md) | Duplicate selected control points |
| [bpy.ops.curve.duplicate_move](../Operators/curve/duplicate_move.md) | Duplicate curve and move |
| [bpy.ops.curve.extrude](../Operators/curve/extrude.md) | Extrude selected control point(s) |
| [bpy.ops.curve.extrude_move](../Operators/curve/extrude_move.md) | Extrude curve and move result |
| [bpy.ops.curve.handle_type_set](../Operators/curve/handle_type_set.md) | Set type of handles for selected control points |
| [bpy.ops.curve.hide](../Operators/curve/hide.md) | Hide (un)selected control points |
| [bpy.ops.curve.make_segment](../Operators/curve/make_segment.md) | Join two curves by their selected ends |
| [bpy.ops.curve.match_texture_space](../Operators/curve/match_texture_space.md) | Match texture space to object's bounding box |
| [bpy.ops.curve.normals_make_consistent](../Operators/curve/normals_make_consistent.md) | Recalculate the direction of selected handles |
| [bpy.ops.curve.pen](../Operators/curve/pen.md) | Construct and edit splines |
| [bpy.ops.curve.primitive_bezier_circle_add](../Operators/curve/primitive_bezier_circle_add.md) | Construct a Bézier Circle |
| [bpy.ops.curve.primitive_bezier_curve_add](../Operators/curve/primitive_bezier_curve_add.md) | Construct a Bézier Curve |
| [bpy.ops.curve.primitive_nurbs_circle_add](../Operators/curve/primitive_nurbs_circle_add.md) | Construct a Nurbs Circle |
| [bpy.ops.curve.primitive_nurbs_curve_add](../Operators/curve/primitive_nurbs_curve_add.md) | Construct a Nurbs Curve |
| [bpy.ops.curve.primitive_nurbs_path_add](../Operators/curve/primitive_nurbs_path_add.md) | Construct a Path |
| [bpy.ops.curve.radius_set](../Operators/curve/radius_set.md) | Set per-point radius which is used for bevel tapering |
| [bpy.ops.curve.reveal](../Operators/curve/reveal.md) | Reveal hidden control points |
| [bpy.ops.curve.select_all](../Operators/curve/select_all.md) | (De)select all control points |
| [bpy.ops.curve.select_less](../Operators/curve/select_less.md) | Deselect control points at the boundary of each selection region |
| [bpy.ops.curve.select_linked](../Operators/curve/select_linked.md) | Select all control points linked to the current selection |
| [bpy.ops.curve.select_linked_pick](../Operators/curve/select_linked_pick.md) | Select all control points linked to already selected ones |
| [bpy.ops.curve.select_more](../Operators/curve/select_more.md) | Select control points at the boundary of each selection region |
| [bpy.ops.curve.select_next](../Operators/curve/select_next.md) | Select control points following already selected ones along the curves |
| [bpy.ops.curve.select_nth](../Operators/curve/select_nth.md) | Deselect every Nth point starting from the active one |
| [bpy.ops.curve.select_previous](../Operators/curve/select_previous.md) | Select control points preceding already selected ones along the curves |
| [bpy.ops.curve.select_random](../Operators/curve/select_random.md) | Randomly select some control points |
| [bpy.ops.curve.select_row](../Operators/curve/select_row.md) | Select a row of control points including active one. Successive use on the same point switches between U/V directions |
| [bpy.ops.curve.select_similar](../Operators/curve/select_similar.md) | Select similar curve points by property type |
| [bpy.ops.curve.separate](../Operators/curve/separate.md) | Separate selected points from connected unselected points into a new object |
| [bpy.ops.curve.shade_flat](../Operators/curve/shade_flat.md) | Set shading to flat |
| [bpy.ops.curve.shade_smooth](../Operators/curve/shade_smooth.md) | Set shading to smooth |
| [bpy.ops.curve.shortest_path_pick](../Operators/curve/shortest_path_pick.md) | Select shortest path between two selections |
| [bpy.ops.curve.smooth](../Operators/curve/smooth.md) | Flatten angles of selected points |
| [bpy.ops.curve.smooth_radius](../Operators/curve/smooth_radius.md) | Interpolate radii of selected points |
| [bpy.ops.curve.smooth_tilt](../Operators/curve/smooth_tilt.md) | Interpolate tilt of selected points |
| [bpy.ops.curve.smooth_weight](../Operators/curve/smooth_weight.md) | Interpolate weight of selected points |
| [bpy.ops.curve.spin](../Operators/curve/spin.md) | Extrude selected boundary row around pivot point and current view axis |
| [bpy.ops.curve.spline_type_set](../Operators/curve/spline_type_set.md) | Set type of active spline |
| [bpy.ops.curve.spline_weight_set](../Operators/curve/spline_weight_set.md) | Set softbody goal weight for selected points |
| [bpy.ops.curve.split](../Operators/curve/split.md) | Split off selected points from connected unselected points |
| [bpy.ops.curve.switch_direction](../Operators/curve/switch_direction.md) | Switch direction of selected splines |
| [bpy.ops.curve.tilt_clear](../Operators/curve/tilt_clear.md) | Clear the tilt of selected control points |
| [bpy.ops.curve.vertex_add](../Operators/curve/vertex_add.md) | Add a new control point (linked to only selected end-curve one, if any) |

## Sparse or excluded operations

These genuine names remain searchable here and in the raw snapshot; they did not receive standalone cards.

| Call | Description | Reason |
| --- | --- | --- |
| `bpy.ops.curve.decimate` | Simplify selected curves | Sparse description below four words and no parameter description at least four words; namespace row only. |
| `bpy.ops.curve.subdivide` | Subdivide selected segments | Sparse description below four words and no parameter description at least four words; namespace row only. |
