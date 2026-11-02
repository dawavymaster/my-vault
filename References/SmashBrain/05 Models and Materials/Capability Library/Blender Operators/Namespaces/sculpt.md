---
title: "Blender operators — sculpt"
date: 2026-10-17
tags: [index, blender-operators]
evidence: imported-unreviewed
implementation: false
---

# sculpt operators

Related: [Operator archive](../INDEX.md) · [Method and limitations](../METHOD.md)

These are registered names grouped by their actual `bpy.ops` namespace. Namespace membership does not establish required editor context or permission to execute.

## Documented operation cards

| Call | Installed description |
| --- | --- |
| [bpy.ops.sculpt.brush_stroke](../Operators/sculpt/brush_stroke.md) | Sculpt a stroke into the geometry |
| [bpy.ops.sculpt.cloth_filter](../Operators/sculpt/cloth_filter.md) | Applies a cloth simulation deformation to the entire mesh |
| [bpy.ops.sculpt.color_filter](../Operators/sculpt/color_filter.md) | Applies a filter to modify the active color attribute |
| [bpy.ops.sculpt.detail_flood_fill](../Operators/sculpt/detail_flood_fill.md) | Flood fill the mesh with the selected detail setting |
| [bpy.ops.sculpt.dynamic_topology_toggle](../Operators/sculpt/dynamic_topology_toggle.md) | Dynamic topology alters the mesh topology while sculpting |
| [bpy.ops.sculpt.dyntopo_detail_size_edit](../Operators/sculpt/dyntopo_detail_size_edit.md) | Modify the detail size of dyntopo interactively |
| [bpy.ops.sculpt.expand](../Operators/sculpt/expand.md) | Generic sculpt expand operator |
| [bpy.ops.sculpt.face_set_box_gesture](../Operators/sculpt/face_set_box_gesture.md) | Add a face set in a rectangle defined by the cursor |
| [bpy.ops.sculpt.face_set_change_visibility](../Operators/sculpt/face_set_change_visibility.md) | Change the visibility of the Face Sets of the sculpt |
| [bpy.ops.sculpt.face_set_edit](../Operators/sculpt/face_set_edit.md) | Edits the current active Face Set |
| [bpy.ops.sculpt.face_set_lasso_gesture](../Operators/sculpt/face_set_lasso_gesture.md) | Add a face set in a shape defined by the cursor |
| [bpy.ops.sculpt.face_set_line_gesture](../Operators/sculpt/face_set_line_gesture.md) | Add a face set to one side of a line defined by the cursor |
| [bpy.ops.sculpt.face_set_polyline_gesture](../Operators/sculpt/face_set_polyline_gesture.md) | Add a face set in a shape defined by the cursor |
| [bpy.ops.sculpt.face_sets_create](../Operators/sculpt/face_sets_create.md) | Create a new Face Set |
| [bpy.ops.sculpt.face_sets_init](../Operators/sculpt/face_sets_init.md) | Initializes all Face Sets in the mesh |
| [bpy.ops.sculpt.face_sets_randomize_colors](../Operators/sculpt/face_sets_randomize_colors.md) | Generates a new set of random colors to render the Face Sets in the viewport |
| [bpy.ops.sculpt.mask_by_color](../Operators/sculpt/mask_by_color.md) | Creates a mask based on the active color attribute |
| [bpy.ops.sculpt.mask_filter](../Operators/sculpt/mask_filter.md) | Applies a filter to modify the current mask |
| [bpy.ops.sculpt.mask_from_boundary](../Operators/sculpt/mask_from_boundary.md) | Creates a mask based on the boundaries of the surface |
| [bpy.ops.sculpt.mask_from_cavity](../Operators/sculpt/mask_from_cavity.md) | Creates a mask based on the curvature of the surface |
| [bpy.ops.sculpt.mask_init](../Operators/sculpt/mask_init.md) | Creates a new mask for the entire mesh |
| [bpy.ops.sculpt.mesh_filter](../Operators/sculpt/mesh_filter.md) | Applies a filter to modify the current mesh |
| [bpy.ops.sculpt.optimize](../Operators/sculpt/optimize.md) | Recalculate the sculpt BVH to improve performance |
| [bpy.ops.sculpt.project_line_gesture](../Operators/sculpt/project_line_gesture.md) | Project the geometry onto a plane defined by a line |
| [bpy.ops.sculpt.sample_color](../Operators/sculpt/sample_color.md) | Sample the vertex color of the active vertex |
| [bpy.ops.sculpt.sample_detail_size](../Operators/sculpt/sample_detail_size.md) | Sample the mesh detail on clicked point |
| [bpy.ops.sculpt.sculptmode_toggle](../Operators/sculpt/sculptmode_toggle.md) | Toggle sculpt mode in 3D view |
| [bpy.ops.sculpt.set_persistent_base](../Operators/sculpt/set_persistent_base.md) | Reset the copy of the mesh that is being sculpted on |
| [bpy.ops.sculpt.set_pivot_position](../Operators/sculpt/set_pivot_position.md) | Sets the sculpt transform pivot position |
| [bpy.ops.sculpt.symmetrize](../Operators/sculpt/symmetrize.md) | Symmetrize the topology modifications |
| [bpy.ops.sculpt.trim_box_gesture](../Operators/sculpt/trim_box_gesture.md) | Execute a boolean operation on the mesh and a rectangle defined by the cursor |
| [bpy.ops.sculpt.trim_lasso_gesture](../Operators/sculpt/trim_lasso_gesture.md) | Execute a boolean operation on the mesh and a shape defined by the cursor |
| [bpy.ops.sculpt.trim_line_gesture](../Operators/sculpt/trim_line_gesture.md) | Remove a portion of the mesh on one side of a line |
| [bpy.ops.sculpt.trim_polyline_gesture](../Operators/sculpt/trim_polyline_gesture.md) | Execute a boolean operation on the mesh and a polygonal shape defined by the cursor |
| [bpy.ops.sculpt.uv_sculpt_grab](../Operators/sculpt/uv_sculpt_grab.md) | Grab UVs |
| [bpy.ops.sculpt.uv_sculpt_pinch](../Operators/sculpt/uv_sculpt_pinch.md) | Pinch UVs |
| [bpy.ops.sculpt.uv_sculpt_relax](../Operators/sculpt/uv_sculpt_relax.md) | Relax UVs |
