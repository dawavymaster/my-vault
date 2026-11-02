---
title: "Blender operators — mesh"
date: 2026-10-17
tags: [index, blender-operators]
evidence: imported-unreviewed
implementation: false
---

# mesh operators

Related: [Operator archive](../INDEX.md) · [Method and limitations](../METHOD.md)

These are registered names grouped by their actual `bpy.ops` namespace. Namespace membership does not establish required editor context or permission to execute.

## Documented operation cards

| Call | Installed description |
| --- | --- |
| [bpy.ops.mesh.attribute_set](../Operators/mesh/attribute_set.md) | Set values of the active attribute for selected elements |
| [bpy.ops.mesh.average_normals](../Operators/mesh/average_normals.md) | Average custom normals of selected vertices |
| [bpy.ops.mesh.beautify_fill](../Operators/mesh/beautify_fill.md) | Rearrange some faces to try to get less degenerated geometry |
| [bpy.ops.mesh.bevel](../Operators/mesh/bevel.md) | Cut into selected items at an angle to create bevel or chamfer |
| [bpy.ops.mesh.bisect](../Operators/mesh/bisect.md) | Cut geometry along a plane (click-drag to define plane) |
| [bpy.ops.mesh.blend_from_shape](../Operators/mesh/blend_from_shape.md) | Blend in shape from a shape key |
| [bpy.ops.mesh.bridge_edge_loops](../Operators/mesh/bridge_edge_loops.md) | Create a bridge of faces between two or more selected edge loops |
| [bpy.ops.mesh.colors_reverse](../Operators/mesh/colors_reverse.md) | Flip direction of face corner color attribute inside faces |
| [bpy.ops.mesh.colors_rotate](../Operators/mesh/colors_rotate.md) | Rotate face corner color attribute inside faces |
| [bpy.ops.mesh.convex_hull](../Operators/mesh/convex_hull.md) | Enclose selected vertices in a convex polyhedron |
| [bpy.ops.mesh.customdata_custom_splitnormals_add](../Operators/mesh/customdata_custom_splitnormals_add.md) | Add a custom split normals layer, if none exists yet |
| [bpy.ops.mesh.customdata_custom_splitnormals_clear](../Operators/mesh/customdata_custom_splitnormals_clear.md) | Remove the custom split normals layer, if it exists |
| [bpy.ops.mesh.customdata_mask_clear](../Operators/mesh/customdata_mask_clear.md) | Clear vertex sculpt masking data from the mesh |
| [bpy.ops.mesh.customdata_skin_add](../Operators/mesh/customdata_skin_add.md) | Add a vertex skin layer |
| [bpy.ops.mesh.customdata_skin_clear](../Operators/mesh/customdata_skin_clear.md) | Clear vertex skin layer |
| [bpy.ops.mesh.decimate](../Operators/mesh/decimate.md) | Simplify geometry by collapsing edges |
| [bpy.ops.mesh.delete](../Operators/mesh/delete.md) | Delete selected vertices, edges or faces |
| [bpy.ops.mesh.delete_edgeloop](../Operators/mesh/delete_edgeloop.md) | Delete an edge loop by merging the faces on each side |
| [bpy.ops.mesh.delete_loose](../Operators/mesh/delete_loose.md) | Delete loose vertices, edges or faces |
| [bpy.ops.mesh.dissolve_degenerate](../Operators/mesh/dissolve_degenerate.md) | Dissolve zero area faces and zero length edges |
| [bpy.ops.mesh.dissolve_edges](../Operators/mesh/dissolve_edges.md) | Dissolve edges, merging faces |
| [bpy.ops.mesh.dissolve_limited](../Operators/mesh/dissolve_limited.md) | Dissolve selected edges and vertices, limited by the angle of surrounding geometry |
| [bpy.ops.mesh.dissolve_mode](../Operators/mesh/dissolve_mode.md) | Dissolve geometry based on the selection mode |
| [bpy.ops.mesh.dissolve_verts](../Operators/mesh/dissolve_verts.md) | Dissolve vertices, merge edges and faces |
| [bpy.ops.mesh.dupli_extrude_cursor](../Operators/mesh/dupli_extrude_cursor.md) | Duplicate and extrude selected vertices, edges or faces towards the mouse cursor |
| [bpy.ops.mesh.duplicate](../Operators/mesh/duplicate.md) | Duplicate selected vertices, edges or faces |
| [bpy.ops.mesh.duplicate_move](../Operators/mesh/duplicate_move.md) | Duplicate mesh and move |
| [bpy.ops.mesh.edge_collapse](../Operators/mesh/edge_collapse.md) | Collapse isolated edge and face regions, merging data such as UVs and color attributes. This can collapse edge-rings as well as regions of connected faces into vertices |
| [bpy.ops.mesh.edge_face_add](../Operators/mesh/edge_face_add.md) | Add an edge or face to selected |
| [bpy.ops.mesh.edge_rotate](../Operators/mesh/edge_rotate.md) | Rotate selected edge or adjoining faces |
| [bpy.ops.mesh.edge_split](../Operators/mesh/edge_split.md) | Split selected edges so that each neighbor face gets its own copy |
| [bpy.ops.mesh.edgering_select](../Operators/mesh/edgering_select.md) | Select an edge ring |
| [bpy.ops.mesh.edges_select_sharp](../Operators/mesh/edges_select_sharp.md) | Select all sharp enough edges |
| [bpy.ops.mesh.extrude_context_move](../Operators/mesh/extrude_context_move.md) | Extrude region together along the average normal |
| [bpy.ops.mesh.extrude_edges_indiv](../Operators/mesh/extrude_edges_indiv.md) | Extrude individual edges only |
| [bpy.ops.mesh.extrude_edges_move](../Operators/mesh/extrude_edges_move.md) | Extrude edges and move result |
| [bpy.ops.mesh.extrude_faces_indiv](../Operators/mesh/extrude_faces_indiv.md) | Extrude individual faces only |
| [bpy.ops.mesh.extrude_faces_move](../Operators/mesh/extrude_faces_move.md) | Extrude each individual face separately along local normals |
| [bpy.ops.mesh.extrude_manifold](../Operators/mesh/extrude_manifold.md) | Extrude, dissolves edges whose faces form a flat surface and intersect new edges |
| [bpy.ops.mesh.extrude_region](../Operators/mesh/extrude_region.md) | Extrude region of faces |
| [bpy.ops.mesh.extrude_region_move](../Operators/mesh/extrude_region_move.md) | Extrude region and move result |
| [bpy.ops.mesh.extrude_region_shrink_fatten](../Operators/mesh/extrude_region_shrink_fatten.md) | Extrude region together along local normals |
| [bpy.ops.mesh.extrude_repeat](../Operators/mesh/extrude_repeat.md) | Extrude selected vertices, edges or faces repeatedly |
| [bpy.ops.mesh.extrude_vertices_move](../Operators/mesh/extrude_vertices_move.md) | Extrude vertices and move result |
| [bpy.ops.mesh.extrude_verts_indiv](../Operators/mesh/extrude_verts_indiv.md) | Extrude individual vertices only |
| [bpy.ops.mesh.face_set_extract](../Operators/mesh/face_set_extract.md) | Create a new mesh object from the selected Face Set |
| [bpy.ops.mesh.face_split_by_edges](../Operators/mesh/face_split_by_edges.md) | Weld loose edges into faces (splitting them into new faces) |
| [bpy.ops.mesh.faces_mirror_uv](../Operators/mesh/faces_mirror_uv.md) | Copy mirror UV coordinates on the X axis based on a mirrored mesh |
| [bpy.ops.mesh.faces_select_linked_flat](../Operators/mesh/faces_select_linked_flat.md) | Select linked faces by angle |
| [bpy.ops.mesh.faces_shade_smooth](../Operators/mesh/faces_shade_smooth.md) | Display faces smooth (using vertex normals) |
| [bpy.ops.mesh.fill](../Operators/mesh/fill.md) | Fill a selected edge loop with faces |
| [bpy.ops.mesh.fill_grid](../Operators/mesh/fill_grid.md) | Fill grid from two loops |
| [bpy.ops.mesh.fill_holes](../Operators/mesh/fill_holes.md) | Fill in holes (boundary edge loops) |
| [bpy.ops.mesh.flip_normals](../Operators/mesh/flip_normals.md) | Flip the direction of selected faces' normals (and of their vertices) |
| [bpy.ops.mesh.flip_quad_tessellation](../Operators/mesh/flip_quad_tessellation.md) | Flips the tessellation of selected quads |
| [bpy.ops.mesh.hide](../Operators/mesh/hide.md) | Hide (un)selected vertices, edges or faces |
| [bpy.ops.mesh.inset](../Operators/mesh/inset.md) | Inset new faces into selected faces |
| [bpy.ops.mesh.intersect](../Operators/mesh/intersect.md) | Cut an intersection into faces |
| [bpy.ops.mesh.intersect_boolean](../Operators/mesh/intersect_boolean.md) | Cut solid geometry from selected to unselected |
| [bpy.ops.mesh.knife_project](../Operators/mesh/knife_project.md) | Use other objects outlines and boundaries to project knife cuts |
| [bpy.ops.mesh.knife_tool](../Operators/mesh/knife_tool.md) | Cut new topology |
| [bpy.ops.mesh.loop_multi_select](../Operators/mesh/loop_multi_select.md) | Select a loop of connected edges by connection type |
| [bpy.ops.mesh.loop_select](../Operators/mesh/loop_select.md) | Select a loop of connected edges |
| [bpy.ops.mesh.loop_to_region](../Operators/mesh/loop_to_region.md) | Select region of faces inside of a selected loop of edges |
| [bpy.ops.mesh.loopcut](../Operators/mesh/loopcut.md) | Add a new loop between existing loops |
| [bpy.ops.mesh.loopcut_slide](../Operators/mesh/loopcut_slide.md) | Cut mesh loop and slide it |
| [bpy.ops.mesh.mark_freestyle_edge](../Operators/mesh/mark_freestyle_edge.md) | (Un)mark selected edges as Freestyle feature edges |
| [bpy.ops.mesh.mark_freestyle_face](../Operators/mesh/mark_freestyle_face.md) | (Un)mark selected faces for exclusion from Freestyle feature edge detection |
| [bpy.ops.mesh.mark_seam](../Operators/mesh/mark_seam.md) | (Un)mark selected edges as a seam |
| [bpy.ops.mesh.mark_sharp](../Operators/mesh/mark_sharp.md) | (Un)mark selected edges as sharp |
| [bpy.ops.mesh.merge](../Operators/mesh/merge.md) | Merge selected vertices |
| [bpy.ops.mesh.merge_normals](../Operators/mesh/merge_normals.md) | Merge custom normals of selected vertices |
| [bpy.ops.mesh.mod_weighted_strength](../Operators/mesh/mod_weighted_strength.md) | Set/Get strength of face (used in Weighted Normal modifier) |
| [bpy.ops.mesh.normals_make_consistent](../Operators/mesh/normals_make_consistent.md) | Make face and vertex normals point either outside or inside the mesh |
| [bpy.ops.mesh.normals_tools](../Operators/mesh/normals_tools.md) | Custom normals tools using Normal Vector of UI |
| [bpy.ops.mesh.offset_edge_loops](../Operators/mesh/offset_edge_loops.md) | Create offset edge loop from the current selection |
| [bpy.ops.mesh.offset_edge_loops_slide](../Operators/mesh/offset_edge_loops_slide.md) | Offset edge loop slide |
| [bpy.ops.mesh.paint_mask_extract](../Operators/mesh/paint_mask_extract.md) | Create a new mesh object from the current paint mask |
| [bpy.ops.mesh.paint_mask_slice](../Operators/mesh/paint_mask_slice.md) | Slices the paint mask from the mesh |
| [bpy.ops.mesh.point_normals](../Operators/mesh/point_normals.md) | Point selected custom normals to specified Target |
| [bpy.ops.mesh.poke](../Operators/mesh/poke.md) | Split a face into a fan |
| [bpy.ops.mesh.primitive_circle_add](../Operators/mesh/primitive_circle_add.md) | Construct a circle mesh |
| [bpy.ops.mesh.primitive_cone_add](../Operators/mesh/primitive_cone_add.md) | Construct a conic mesh |
| [bpy.ops.mesh.primitive_cube_add](../Operators/mesh/primitive_cube_add.md) | Construct a cube mesh that consists of six square faces |
| [bpy.ops.mesh.primitive_cube_add_gizmo](../Operators/mesh/primitive_cube_add_gizmo.md) | Construct a cube mesh |
| [bpy.ops.mesh.primitive_cylinder_add](../Operators/mesh/primitive_cylinder_add.md) | Construct a cylinder mesh |
| [bpy.ops.mesh.primitive_grid_add](../Operators/mesh/primitive_grid_add.md) | Construct a subdivided plane mesh |
| [bpy.ops.mesh.primitive_ico_sphere_add](../Operators/mesh/primitive_ico_sphere_add.md) | Construct a spherical mesh that consists of equally sized triangles |
| [bpy.ops.mesh.primitive_monkey_add](../Operators/mesh/primitive_monkey_add.md) | Construct a Suzanne mesh |
| [bpy.ops.mesh.primitive_plane_add](../Operators/mesh/primitive_plane_add.md) | Construct a filled planar mesh with 4 vertices |
| [bpy.ops.mesh.primitive_torus_add](../Operators/mesh/primitive_torus_add.md) | Construct a torus mesh |
| [bpy.ops.mesh.primitive_uv_sphere_add](../Operators/mesh/primitive_uv_sphere_add.md) | Construct a spherical mesh with quad faces, except for triangle faces at the top and bottom |
| [bpy.ops.mesh.quads_convert_to_tris](../Operators/mesh/quads_convert_to_tris.md) | Triangulate selected faces |
| [bpy.ops.mesh.region_to_loop](../Operators/mesh/region_to_loop.md) | Select boundary edges around the selected faces |
| [bpy.ops.mesh.remove_doubles](../Operators/mesh/remove_doubles.md) | Merge vertices based on their proximity |
| [bpy.ops.mesh.reveal](../Operators/mesh/reveal.md) | Reveal all hidden vertices, edges and faces |
| [bpy.ops.mesh.rip](../Operators/mesh/rip.md) | Disconnect vertex or edges from connected geometry |
| [bpy.ops.mesh.rip_edge](../Operators/mesh/rip_edge.md) | Extend vertices along the edge closest to the cursor |
| [bpy.ops.mesh.rip_edge_move](../Operators/mesh/rip_edge_move.md) | Extend vertices and move the result |
| [bpy.ops.mesh.rip_move](../Operators/mesh/rip_move.md) | Rip polygons and move the result |
| [bpy.ops.mesh.screw](../Operators/mesh/screw.md) | Extrude selected vertices in screw-shaped rotation around the cursor in indicated viewport |
| [bpy.ops.mesh.select_all](../Operators/mesh/select_all.md) | (De)select all vertices, edges or faces |
| [bpy.ops.mesh.select_axis](../Operators/mesh/select_axis.md) | Select all data in the mesh on a single axis |
| [bpy.ops.mesh.select_by_attribute](../Operators/mesh/select_by_attribute.md) | Select elements based on the active boolean attribute |
| [bpy.ops.mesh.select_by_pole_count](../Operators/mesh/select_by_pole_count.md) | Select vertices at poles by the number of connected edges. In edge and face mode the geometry connected to the vertices is selected |
| [bpy.ops.mesh.select_face_by_sides](../Operators/mesh/select_face_by_sides.md) | Select vertices or faces by the number of face sides |
| [bpy.ops.mesh.select_interior_faces](../Operators/mesh/select_interior_faces.md) | Select faces where all edges have more than 2 face users |
| [bpy.ops.mesh.select_less](../Operators/mesh/select_less.md) | Deselect vertices, edges or faces at the boundary of each selection region |
| [bpy.ops.mesh.select_linked](../Operators/mesh/select_linked.md) | Select all vertices connected to the current selection |
| [bpy.ops.mesh.select_linked_pick](../Operators/mesh/select_linked_pick.md) | (De)select all vertices linked to the edge under the mouse cursor |
| [bpy.ops.mesh.select_loose](../Operators/mesh/select_loose.md) | Select loose geometry based on the selection mode |
| [bpy.ops.mesh.select_mirror](../Operators/mesh/select_mirror.md) | Select mesh items at mirrored locations |
| [bpy.ops.mesh.select_mode](../Operators/mesh/select_mode.md) | Change selection mode |
| [bpy.ops.mesh.select_more](../Operators/mesh/select_more.md) | Select more vertices, edges or faces connected to initial selection |
| [bpy.ops.mesh.select_next_item](../Operators/mesh/select_next_item.md) | Select the next element (using selection order) |
| [bpy.ops.mesh.select_non_manifold](../Operators/mesh/select_non_manifold.md) | Select all non-manifold vertices or edges |
| [bpy.ops.mesh.select_nth](../Operators/mesh/select_nth.md) | Deselect every Nth element starting from the active vertex, edge or face |
| [bpy.ops.mesh.select_prev_item](../Operators/mesh/select_prev_item.md) | Select the previous element (using selection order) |
| [bpy.ops.mesh.select_random](../Operators/mesh/select_random.md) | Randomly select vertices |
| [bpy.ops.mesh.select_similar](../Operators/mesh/select_similar.md) | Select similar vertices, edges or faces by property types |
| [bpy.ops.mesh.select_similar_region](../Operators/mesh/select_similar_region.md) | Select similar face regions to the current selection |
| [bpy.ops.mesh.select_ungrouped](../Operators/mesh/select_ungrouped.md) | Select vertices without a group |
| [bpy.ops.mesh.separate](../Operators/mesh/separate.md) | Separate selected geometry into a new mesh |
| [bpy.ops.mesh.set_normals_from_faces](../Operators/mesh/set_normals_from_faces.md) | Set the custom normals from the selected faces ones |
| [bpy.ops.mesh.set_sharpness_by_angle](../Operators/mesh/set_sharpness_by_angle.md) | Set edge sharpness based on the angle between neighboring faces |
| [bpy.ops.mesh.shape_propagate_to_all](../Operators/mesh/shape_propagate_to_all.md) | Apply selected vertex locations to all other shape keys |
| [bpy.ops.mesh.shortest_path_pick](../Operators/mesh/shortest_path_pick.md) | Select shortest path between two selections |
| [bpy.ops.mesh.shortest_path_select](../Operators/mesh/shortest_path_select.md) | Selected shortest path between two vertices/edges/faces |
| [bpy.ops.mesh.smooth_normals](../Operators/mesh/smooth_normals.md) | Smooth custom normals based on adjacent vertex normals |
| [bpy.ops.mesh.solidify](../Operators/mesh/solidify.md) | Create a solid skin by extruding, compensating for sharp angles |
| [bpy.ops.mesh.sort_elements](../Operators/mesh/sort_elements.md) | The order of selected vertices/edges/faces is modified, based on a given method |
| [bpy.ops.mesh.spin](../Operators/mesh/spin.md) | Extrude selected vertices in a circle around the cursor in indicated viewport |
| [bpy.ops.mesh.split](../Operators/mesh/split.md) | Split off selected geometry from connected unselected geometry |
| [bpy.ops.mesh.split_normals](../Operators/mesh/split_normals.md) | Split custom normals of selected vertices |
| [bpy.ops.mesh.subdivide](../Operators/mesh/subdivide.md) | Subdivide selected edges |
| [bpy.ops.mesh.subdivide_edgering](../Operators/mesh/subdivide_edgering.md) | Subdivide perpendicular edges to the selected edge-ring |
| [bpy.ops.mesh.symmetrize](../Operators/mesh/symmetrize.md) | Enforce symmetry (both form and topological) across an axis |
| [bpy.ops.mesh.symmetry_snap](../Operators/mesh/symmetry_snap.md) | Snap vertex pairs to their mirrored locations |
| [bpy.ops.mesh.tris_convert_to_quads](../Operators/mesh/tris_convert_to_quads.md) | Join triangles into quads |
| [bpy.ops.mesh.unsubdivide](../Operators/mesh/unsubdivide.md) | Un-subdivide selected edges and faces |
| [bpy.ops.mesh.uvs_reverse](../Operators/mesh/uvs_reverse.md) | Flip direction of UV coordinates inside faces |
| [bpy.ops.mesh.uvs_rotate](../Operators/mesh/uvs_rotate.md) | Rotate UV coordinates inside faces |
| [bpy.ops.mesh.vert_connect](../Operators/mesh/vert_connect.md) | Connect selected vertices of faces, splitting the face |
| [bpy.ops.mesh.vert_connect_concave](../Operators/mesh/vert_connect_concave.md) | Make all faces convex |
| [bpy.ops.mesh.vert_connect_nonplanar](../Operators/mesh/vert_connect_nonplanar.md) | Split non-planar faces that exceed the angle threshold |
| [bpy.ops.mesh.vert_connect_path](../Operators/mesh/vert_connect_path.md) | Connect vertices by their selection order, creating edges, splitting faces |
| [bpy.ops.mesh.vertices_smooth](../Operators/mesh/vertices_smooth.md) | Flatten angles of selected vertices |
| [bpy.ops.mesh.vertices_smooth_laplacian](../Operators/mesh/vertices_smooth_laplacian.md) | Laplacian smooth of selected vertices |
| [bpy.ops.mesh.wireframe](../Operators/mesh/wireframe.md) | Create a solid wireframe from faces |

## Sparse or excluded operations

These genuine names remain searchable here and in the raw snapshot; they did not receive standalone cards.

| Call | Description | Reason |
| --- | --- | --- |
| `bpy.ops.mesh.dissolve_faces` | Dissolve faces | Sparse description below four words and no parameter description at least four words; namespace row only. |
| `bpy.ops.mesh.extrude_context` | Extrude selection | Sparse description below four words and no parameter description at least four words; namespace row only. |
| `bpy.ops.mesh.face_make_planar` | Flatten selected faces | Sparse description below four words and no parameter description at least four words; namespace row only. |
| `bpy.ops.mesh.faces_shade_flat` | Display faces flat | Sparse description below four words and no parameter description at least four words; namespace row only. |
| `bpy.ops.mesh.polybuild_delete_at_cursor` | (undocumented operator) | Operator description explicitly undocumented; retained in snapshot, no standalone card. |
| `bpy.ops.mesh.polybuild_dissolve_at_cursor` | (undocumented operator) | Operator description explicitly undocumented; retained in snapshot, no standalone card. |
| `bpy.ops.mesh.polybuild_extrude_at_cursor_move` | (undocumented operator) | Operator description explicitly undocumented; retained in snapshot, no standalone card. |
| `bpy.ops.mesh.polybuild_face_at_cursor` | (undocumented operator) | Operator description explicitly undocumented; retained in snapshot, no standalone card. |
| `bpy.ops.mesh.polybuild_face_at_cursor_move` | (undocumented operator) | Operator description explicitly undocumented; retained in snapshot, no standalone card. |
| `bpy.ops.mesh.polybuild_split_at_cursor` | (undocumented operator) | Operator description explicitly undocumented; retained in snapshot, no standalone card. |
| `bpy.ops.mesh.polybuild_split_at_cursor_move` | (undocumented operator) | Operator description explicitly undocumented; retained in snapshot, no standalone card. |
| `bpy.ops.mesh.polybuild_transform_at_cursor` | (undocumented operator) | Operator description explicitly undocumented; retained in snapshot, no standalone card. |
| `bpy.ops.mesh.polybuild_transform_at_cursor_move` | (undocumented operator) | Operator description explicitly undocumented; retained in snapshot, no standalone card. |
| `bpy.ops.mesh.uv_texture_add` | Add UV map | Sparse description below four words and no parameter description at least four words; namespace row only. |
| `bpy.ops.mesh.uv_texture_remove` | Remove UV map | Sparse description below four words and no parameter description at least four words; namespace row only. |
