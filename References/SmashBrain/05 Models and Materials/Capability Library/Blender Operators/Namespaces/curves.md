---
title: "Blender operators — curves"
date: 2026-10-17
tags: [index, blender-operators]
evidence: imported-unreviewed
implementation: false
---

# curves operators

Related: [Operator archive](../INDEX.md) · [Method and limitations](../METHOD.md)

These are registered names grouped by their actual `bpy.ops` namespace. Namespace membership does not establish required editor context or permission to execute.

## Documented operation cards

| Call | Installed description |
| --- | --- |
| [bpy.ops.curves.add_bezier](../Operators/curves/add_bezier.md) | Add new bezier curve |
| [bpy.ops.curves.add_circle](../Operators/curves/add_circle.md) | Add new circle curve |
| [bpy.ops.curves.attribute_set](../Operators/curves/attribute_set.md) | Set values of the active attribute for selected elements |
| [bpy.ops.curves.convert_from_particle_system](../Operators/curves/convert_from_particle_system.md) | Add a new curves object based on the current state of the particle system |
| [bpy.ops.curves.convert_to_particle_system](../Operators/curves/convert_to_particle_system.md) | Add a new or update an existing hair particle system on the surface object |
| [bpy.ops.curves.curve_type_set](../Operators/curves/curve_type_set.md) | Set type of selected curves |
| [bpy.ops.curves.cyclic_toggle](../Operators/curves/cyclic_toggle.md) | Make active curve closed/opened loop |
| [bpy.ops.curves.delete](../Operators/curves/delete.md) | Remove selected control points or curves |
| [bpy.ops.curves.draw](../Operators/curves/draw.md) | Draw a freehand curve |
| [bpy.ops.curves.duplicate](../Operators/curves/duplicate.md) | Copy selected points or curves |
| [bpy.ops.curves.duplicate_move](../Operators/curves/duplicate_move.md) | Make copies of selected elements and move them |
| [bpy.ops.curves.extrude](../Operators/curves/extrude.md) | Extrude selected control point(s) |
| [bpy.ops.curves.extrude_move](../Operators/curves/extrude_move.md) | Extrude curve and move result |
| [bpy.ops.curves.handle_type_set](../Operators/curves/handle_type_set.md) | Set the handle type for bezier curves |
| [bpy.ops.curves.sculptmode_toggle](../Operators/curves/sculptmode_toggle.md) | Enter/Exit sculpt mode for curves |
| [bpy.ops.curves.select_all](../Operators/curves/select_all.md) | (De)select all control points |
| [bpy.ops.curves.select_ends](../Operators/curves/select_ends.md) | Select end points of curves |
| [bpy.ops.curves.select_less](../Operators/curves/select_less.md) | Shrink the selection by one point |
| [bpy.ops.curves.select_linked](../Operators/curves/select_linked.md) | Select all points in curves with any point selection |
| [bpy.ops.curves.select_linked_pick](../Operators/curves/select_linked_pick.md) | Select all points in the curve under the cursor |
| [bpy.ops.curves.select_more](../Operators/curves/select_more.md) | Grow the selection by one point |
| [bpy.ops.curves.select_random](../Operators/curves/select_random.md) | Randomizes existing selection or create new random selection |
| [bpy.ops.curves.set_selection_domain](../Operators/curves/set_selection_domain.md) | Change the mode used for selection masking in curves sculpt mode |
| [bpy.ops.curves.snap_curves_to_surface](../Operators/curves/snap_curves_to_surface.md) | Move curves so that the first point is exactly on the surface mesh |
| [bpy.ops.curves.subdivide](../Operators/curves/subdivide.md) | Subdivide selected curve segments |
| [bpy.ops.curves.surface_set](../Operators/curves/surface_set.md) | Use the active object as surface for selected curves objects and set it as the parent |
| [bpy.ops.curves.switch_direction](../Operators/curves/switch_direction.md) | Reverse the direction of the selected curves |
| [bpy.ops.curves.tilt_clear](../Operators/curves/tilt_clear.md) | Clear the tilt of selected control points |
