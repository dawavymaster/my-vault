---
title: "Viewport Overlays"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/3dview/display/overlays.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/display/overlays.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/display/overlays.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.View3DOverlay`. ^rst-bd393a25329a6aa5

# Viewport Overlays

Section anchor. ^rst-d90767f4cd2dee12

**UI reference**
:Mode:      All Modes
:Location:  **Header → Overlays**
Clicking [icon omitted: overlay] (Show Overlays) toggles all overlays in the 3D Viewport.

**Note**
Cameras outline & [passepartout](../../../render/cameras.md#^rst-ff1ead09549cd576) are not considered Viewport overlays.

The drop-down button displays a popover with more detailed settings, which are described below.

Depending on the current [object interaction mode](../modes.md),
there may be a second button with yet more settings, which are also described here.

## General

Section anchor. ^rst-c2b9176e4dba2a3b

The following options are always present, independent of the current mode.
Some of the overlays can be customized in the
[Viewport Preferences](../../preferences/viewport.md).

### Guides

Section anchor. ^rst-2c99d40963fc02f0

Reference anchor: `bpy.types.View3DOverlay.show_ortho_grid`. ^rst-073a26fd73344477

**Grid**
Show grid in orthographic side view.

Reference anchor: `bpy.types.View3DOverlay.show_floor`. ^rst-af33b496745c9828

**Floor**
Show the ground plane in perspective view.

Reference anchor: `bpy.types.View3DOverlay.show_axis`. ^rst-cab86cc9315f5cc0

**Axes**
Show the X, Y and/or Z axis lines.

Reference anchor: `bpy.types.View3DOverlay.grid_scale`. ^rst-9b382996eec57ced

**Scale**
The distance between lines in the grid/floor.

Reference anchor: `bpy.types.View3DOverlay.grid_subdivisions`. ^rst-04c9ee5331241ef6

**Subdivisions**
The number of subdivisions between grid lines.

Reference anchor: `bpy.types.View3DOverlay.show_text`. ^rst-5ac48b4970151889

**Text Info**
Show various bits of information in the top left corner of the viewport.

  - **View Perspective** --
Name of the [View Perspective](../navigate/projections.md),
such as "Top Orthographic" or "User Perspective."
  - **Playback Frame Rate (FPS)** --
Displays the Frames Per Second at which the animation is playing.
By default, Blender goes through every single frame, which may result in an FPS that's lower than
intended (and the animation playing slower than realtime); the FPS turns red in this case.
You can change this behavior in the [Playback popover](../../../animation/animation_editors.md#^rst-6c6fb94a7ab009e8) within an editors
playback controls.
  - **Object Info** --
Shows the current frame in parentheses, followed by the names of the selected
[Collection](../../../scene_layout/collections/index.md),
the [active object](../../../scene_layout/object/selecting.md#^rst-962a2335bc64a6e2), and the active data-block's name.
When applicable, also shows the selected [Shape Key](../../../animation/shape_keys/introduction.md)
and (in angle brackets) the [Marker](../../../animation/markers.md) on the current frame.
If the object has a keyframe on the current frame, the Object Info is displayed in yellow.
  - **Grid Resolution** --
When the view is aligned to a world axis (see [Viewpoint](../navigate/viewpoint.md)),
the Text Info additionally shows the smallest distance between two parallel grid lines.

Reference anchor: `bpy.types.View3DOverlay.show_stats`. ^rst-b6b481ae6e6086bd

**Statistics**
Show information about the amount of objects and geometry.
Note that the counters depend on the current selection.
For example, selecting a mesh gives info on the number of vertices, edges, and faces,
while selecting a light shows the number of lights in the scene.

  - **Objects** -- Number of the selected objects and the total count.
  - **Geometry** -- Displays information about the current scene depending on the mode and object type.
This can be the number of vertices, faces, triangles, or bones.

Reference anchor: `bpy.types.View3DOverlay.show_cursor`. ^rst-96542a7c6f0cb2b6

3D Cursor
Show the [3D Cursor](../3d_cursor.md).

Reference anchor: `bpy.types.View3DOverlay.show_annotation`. ^rst-55a2715c7de7933c

**Annotations**
Show [annotations](../../../interface/annotate_tool.md).

Reference anchor: `bpy.types.View3DOverlay.show_camera_guides`. ^rst-a54cbb0f9c861344

**Camera Guides**
Show camera guides
([Safe Areas](../../../render/cameras.md#^rst-7df71d0630542d27) & [Composition Guides](../../../render/cameras.md#^rst-f18efb50a00abb48)).
Only available in [camera view](../navigate/camera_view.md#^rst-c2b8cfa5cd7f00cc).

Reference anchor: `bpy.types.View3DOverlay.show_look_dev`. ^rst-658fcb55257c73e3

**Reference Spheres**
Show two spheres, one glossy and one diffuse, that react to lighting to assist in look development.
Only available in *Material Preview* shading [Shading Mode](shading.md).
The size of the spheres can be adjusted in the [Viewport Preferences](../../preferences/viewport.md).

### Objects

Section anchor. ^rst-19270cbe2409cad3

Reference anchor: `bpy.types.View3DOverlay.show_extras`. ^rst-50f94059fb805db8

**Extras**
Show objects that don't have geometry (such as empties, cameras and lights).

This also influences the display of:

  - Rigid Body [Collision Shape](../../../physics/rigid_body/properties/collisions.md#^rst-e75f2ff318366c97)
  - Object [Texture Space](../../../scene_layout/object/properties/display.md#^rst-8433d77587dea019)

Reference anchor: `bpy.types.View3DOverlay.show_light_colors`. ^rst-be2db58228bb9cc8

**Light Colors**
Shades the outline of light objects to the color the light produces.

Reference anchor: `bpy.types.View3DOverlay.show_relationship_lines`. ^rst-e80c776e796464cc

**Relationship Lines**
Show dashed lines indicating parent or constraint relationships.

Reference anchor: `bpy.types.View3DOverlay.show_outline_selected`. ^rst-2a06d095c95a665a

**Outline Selected**
Show an outline around selected objects.

Reference anchor: `bpy.types.View3DOverlay.show_bones`. ^rst-2daeab8841277127

**Bones**
Show Bones.

Reference anchor: `bpy.types.View3DOverlay.show_motion_paths`. ^rst-d52fb13f84ff3549

**Motion Paths**
Show the [motion path](../../../animation/motion_paths.md) overlay.

Reference anchor: `bpy.types.View3DOverlay.show_object_origins`. ^rst-d0d91c797c3215cf

**Origin**
Show the [origins](../../../scene_layout/object/origin.md) of the selected objects.

Reference anchor: `bpy.types.View3DOverlay.show_object_origins_all`. ^rst-f4fb33952a8db364

**Origin (All)**
Show the origins of all objects.

Reference anchor: `bpy.types.View3DOverlay.bone_wire_alpha`. ^rst-1cca0447adf8f15d

**Bone Wireframe Opacity**
The maximum opacity used for bones drawn in the *Wireframe*
[shading mode](shading.md) (or in *Solid* shading mode with X-Ray active).
This is helpful when it is necessary to reduce clutter and focus on the mesh rather than bones.

### Geometry

Section anchor. ^rst-434d62d04d98dcbe

Reference anchor: `bpy.types.View3DOverlay.wireframe_threshold`. ^rst-43236b88df51bba2

Reference anchor: `bpy.types.View3DOverlay.show_wireframes`. ^rst-ffd661ca752f76e3

**Wireframe**
Display mesh edges. Similar to [Wireframe Shading](shading.md#^rst-21070e8bd662fc84),
but displays edges on top of existing shading.
The value slider adjusts which edges to display:
lower values hide edges on surfaces that are almost flat, while a value of 1 shows all edges.

Reference anchor: `bpy.types.View3DOverlay.wireframe_opacity`. ^rst-e3c918ebada5229d

**Opacity**
The opacity of the displayed edges, from 0 (invisible) to 1 (fully opaque).

Reference anchor: `bpy.types.View3DOverlay.fade_inactive_alpha`. ^rst-4a6f4649b717e30d

Reference anchor: `bpy.types.View3DOverlay.show_fade_inactive`. ^rst-34baa29001ab6864

**Fade Inactive Geometry**
In modes other than Object Mode, fade out objects that you're not working on.
The slider controls how much they're faded out.

Reference anchor: `bpy.types.View3DOverlay.show_face_orientation`. ^rst-8a88d7f0abbd520f

**Face Orientation**
Highlights the backside of faces in red. In general, if a face is shown in red
on the outside of a mesh, it's most likely oriented incorrectly and needs
to have its normal flipped. This can be done with the [bpy.ops.mesh.flip_normals](../../../modeling/meshes/editing/mesh/normals.md#^rst-70fbede50d984e81)
or [bpy.ops.mesh.normals_make_consistent](../../../modeling/meshes/editing/mesh/normals.md#^rst-a465d0d6b3a4ede5) operators for meshes,
and with the [modeling_surfaces_editing_segments_switch-direction](../../../modeling/surfaces/editing/segments.md#^rst-29e21cde39ed5c9f) operator
for Surface objects.

Reference anchor: `3dview-overlays-view_node`. ^rst-5b573211e4923ebc

### Viewer Node

Section anchor. ^rst-3b682f52cfb5753b

Visualizes [Attributes](../../../modeling/geometry_nodes/attributes_reference.md)
connected to the [Viewer Node](../../../modeling/geometry_nodes/output/viewer.md).

Reference anchor: `bpy.types.View3DOverlay.show_viewer_attribute`. ^rst-5ff971fe55c1c7bf

**Viewer Node**
Visualize the value of the attribute connected to the *Viewer Node* as a grayscale color.

Reference anchor: `bpy.types.View3DOverlay.viewer_attribute_opacity`. ^rst-cc56e6e8af0a29e1

**Color Opacity**
Opacity of the attribute that is currently visualized.

Reference anchor: `bpy.types.View3DOverlay.show_viewer_text`. ^rst-97bd2e9821c55bc7

**Attribute Text**
Show attribute values as text in viewport.

Reference anchor: `bpy.types.SpaceView3D.show_reconstruction`. ^rst-f66f2fbff1bcdb7b

### Motion Tracking

Section anchor. ^rst-54f8b1d03b81e531

Show the [motion tracking](../../../movie_clip/tracking/introduction.md) overlay.

Reference anchor: `bpy.types.SpaceView3D.show_camera_path`. ^rst-02aa96c8a4cc4676

**Camera Path**
Show the reconstructed camera path.

Reference anchor: `bpy.types.SpaceView3D.show_bundle_names`. ^rst-245f55d14e364e17

**Marker Names**
Show the names of the reconstructed tracking markers.

Reference anchor: `bpy.types.SpaceView3D.tracks_display_type`. ^rst-216d3070b3590573

**Tracks**
Change the display of the tracking markers:
plain axes, arrows and so on.

Reference anchor: `bpy.types.SpaceView3D.tracks_display_size`. ^rst-b4533638c77bc08c

**Size**
Change the display size of the tracking markers.

Reference anchor: `3dview-overlay-mesh_edit_mode`. ^rst-52d5b82c1157de60

## Mesh Edit Mode Overlays

Section anchor. ^rst-90030b77cd4a9f46

The following options are available when in Mesh Edit Mode.

Reference anchor: `bpy.types.View3DOverlay.show_faces`. ^rst-d072151a523f78fc

**Faces**
Highlight selected faces. Affects all selection modes.

Reference anchor: `bpy.types.View3DOverlay.show_face_center`. ^rst-f9522c2804c456fe

**Center**
Show face center points in solid shading modes. (They're always shown in wireframe shading mode.)

Only affects face selection mode.

Reference anchor: `bpy.types.View3DOverlay.show_edge_crease`. ^rst-811a469d98c1a78d

**Creases**
Display edges marked with a crease
for the [Subdivision Surface Modifier](../../../modeling/modifiers/generate/subdivision_surface.md).

Reference anchor: `bpy.types.View3DOverlay.show_edge_sharp`. ^rst-bd578dde278adaea

**Sharp**
Display sharp edges, used with the [Edge Split modifier](../../../modeling/modifiers/generate/edge_split.md).

Reference anchor: `bpy.types.View3DOverlay.show_edge_bevel_weight`. ^rst-458eb18eb4e49689

**Bevel**
Display weights created for the [Bevel Modifier](../../../modeling/modifiers/generate/bevel.md).

Reference anchor: `bpy.types.View3DOverlay.show_edge_seams`. ^rst-56251b043fce683e

**Seams**
Display the [UV unwrapping seams](../../../modeling/meshes/uv/unwrapping/seams.md).

Reference anchor: `bpy.types.View3DOverlay.show_extra_indices`. ^rst-3f8e333c04e2377d

**Indices**
Display the indices of selected vertices, edges, and faces.

### Shading

Section anchor. ^rst-175299e4c777e3f5

Reference anchor: `bpy.types.View3DOverlay.show_retopology`. ^rst-1ec5c4546bd9b782

**Retopology**
This overlay is useful when you have a sculpted mesh with the desired shape and
want to recreate it with better topology. It makes the edited mesh see-through
(so that you can see the sculpted mesh underneath it) and optionally renders it
in front of nearby geometry (so that you can see it underneath the sculpted mesh).

Reference anchor: `bpy.types.View3DOverlay.retopology_offset`. ^rst-de42d5832cbcf381

**Offset**
Distance to "move the edited mesh towards the camera." Use this to display the
mesh in front of other objects that would normally occlude it.

Reference anchor: `bpy.types.View3DOverlay.show_weight`. ^rst-94a6de488546801f

**Vertex Groups Weights**
Visualize the weights of the active vertex group,
much like in [Weight Paint](../../../sculpt_paint/weight_paint/introduction.md) mode.

Reference anchor: `bpy.types.ToolSettings.vertex_group_user`. ^rst-e4b5588521cd83e8

**Zero Weights**
Display unreferenced and zero-weighted areas in black.
This helps to identify areas with very low weights that have been painted onto.

- :None: Vertices are displayed in the usual way.
- :Active: Vertices are shown in black if they have no weight in the active vertex group.
- :All: Vertices are shown in black if they have no weight in any vertex group.

### Mesh Analysis

Section anchor. ^rst-af4f6d7a041c591a

Show the [modeling-mesh-analysis](../../../modeling/meshes/mesh_analysis.md#^rst-63ce06fd3316f71f) overlay.

### Measurement

Section anchor. ^rst-4867a3c2e6b9d267

Show numerical measures of the selected elements.
The [bpy.types.UnitSettings](../../../scene_layout/scene/properties.md#^rst-03bd01ab13ee4458) can be set in the Scene properties.

Reference anchor: `bpy.types.View3DOverlay.show_extra_edge_length`. ^rst-c8fe76614c776430

**Edge Length**
Show the length of selected edges.

Reference anchor: `bpy.types.View3DOverlay.show_extra_edge_angle`. ^rst-d21a60105c076d56

**Edge Angle**
Show the angle of selected edges between two faces.

Reference anchor: `bpy.types.View3DOverlay.show_extra_face_area`. ^rst-bcf2710bc084fc38

**Face Area**
Show the area of selected faces.

Reference anchor: `bpy.types.View3DOverlay.show_extra_face_angle`. ^rst-4afe7c419b44f6c8

**Face Angle**
Show the angle of selected face corners.

**Tip**
Geometry connected to the selection is shown while transforming,
allowing you to move a vertex and see the connected edge lengths for example.

**Note**
These values respect the [Transform Space](../../../modeling/meshes/editing/mesh/transform/basic.md#^rst-8bcd431f17e26cc2)
in the Sidebar. Use *Global* if you want the object's scale to be applied to the measurements.

**See also**
The [Measure](../toolbar/measure.md) tool for measuring
arbitrary distances and angles.

Reference anchor: `mesh-display-normals`. ^rst-332148b71b3613b2

### Normals

Section anchor. ^rst-113a1a5826e45b28

Reference anchor: `bpy.types.View3DOverlay.show_vertex_normals`. ^rst-c868e9a1f9d948ad

Reference anchor: `bpy.types.View3DOverlay.show_split_normals`. ^rst-4eff7990bab23a80

Reference anchor: `bpy.types.View3DOverlay.show_face_normals`. ^rst-1b4b531a717acb86

- Display vertex normals
- Display face normals at vertices (split normals)
- Display face normals

Reference anchor: `bpy.types.View3DOverlay.normals_length`. ^rst-adab6b662e8e5ff5

**Size**
The size to show the selected normals.

Reference anchor: `bpy.types.View3DOverlay.use_normals_constant_screen_size`. ^rst-9323a54f6ebdc013

**Constant Screen Size Normals**
Keep the size of normals constant in relation to the zoom level.

### Freestyle

Section anchor. ^rst-8b1461e69c781e21

These settings apply to the [Freestyle](../../../render/freestyle/introduction.md)
Line Art renderer.

Reference anchor: `bpy.types.View3DOverlay.show_freestyle_edge_marks`. ^rst-2ffce16d5e4cb717

**Edge Marks**
Display Freestyle edge marks.

Reference anchor: `bpy.types.View3DOverlay.show_freestyle_face_marks`. ^rst-8f9853a5bb644803

**Face Marks**
Display Freestyle face marks.

## Sculpt Mode Overlays

Section anchor. ^rst-46029a6fe3ed97bf

Reference anchor: `bpy.types.View3DOverlay.show_sculpt_mask`. ^rst-f5314a0b905c6071

Reference anchor: `bpy.types.View3DOverlay.sculpt_mode_mask_opacity`. ^rst-f46b09803eeed902

**Mask**
Show [Masks](../../../sculpt_paint/sculpting/editing/mask.md#^rst-5bb4aa651638113b) as overlays on an object. The opacity of the overlay can be adjusted.

Reference anchor: `bpy.types.View3DOverlay.show_sculpt_face_sets`. ^rst-dc2c65b65a058cc0

Reference anchor: `bpy.types.View3DOverlay.sculpt_mode_face_sets_opacity`. ^rst-18f20b8749176b16

**Face Sets**
Show [Face Sets](../../../sculpt_paint/sculpting/editing/face_sets.md#^rst-576df2af6857dab4) as overlays on an object.
The opacity of the overlay can be adjusted.

## Vertex Paint Overlays

Section anchor. ^rst-6c254748aa882b11

Reference anchor: `bpy.types.View3DOverlay.vertex_paint_mode_opacity`. ^rst-170084d6ac410545

**Stencil Mask Opacity**
Does nothing. (Stencil masks are only available for texture painting.)

Reference anchor: `bpy.types.View3DOverlay.show_paint_wire`. ^rst-e5f4acddbeb01b96

**Show Wire**
Display mesh edges in white (unlike the *Wireframe* overlay which shows them in black).

Reference anchor: `3dview-overlay-weight-paint`. ^rst-ed71177764a2a764

## Weight Paint Overlays

Section anchor. ^rst-2dc81ec703633594

Reference anchor: `bpy.types.View3DOverlay.weight_paint_mode_opacity`. ^rst-d42aff95abfbac3f

**Opacity**
The opacity of the overlay.

**Zero Weights**
Display unreferenced and zero-weighted areas in black.
This helps to identify areas with very low weights that have been painted onto.

- :None: Vertices are displayed in the usual way.
- :Active: Vertices are shown in black if they have no weight in the active vertex group.
- :All: Vertices are shown in black if they have no weight in any vertex group.

Reference anchor: `bpy.types.View3DOverlay.show_wpaint_contours`. ^rst-847560b7ebf5ec0c

**Show Weight Contours**
Show contour lines formed by points with the same interpolated weight.

This visualizes weight variations too small to be seen from colors and can be useful for judging
the smoothness and consistency of gradients, e.g. when using smoothing tools and brushes.

**Show Wire**
Display mesh edges in white (unlike the *Wireframe* overlay which shows them in black).

## Texture Paint Overlays

Section anchor. ^rst-38ef10060dab1096

Reference anchor: `bpy.types.View3DOverlay.texture_paint_mode_opacity`. ^rst-cc68845c4fe80489

**Stencil Mask Opacity**
Opacity of the [stencil mask](../../../sculpt_paint/texture_paint/tool_settings/mask.md) overlay.

## Pose Mode Overlays

Section anchor. ^rst-088608b37c98a1d0

Reference anchor: `bpy.types.View3DOverlay.show_xray_bone`. ^rst-a30d20a92bd6aeb9

Reference anchor: `bpy.types.View3DOverlay.xray_alpha_bone`. ^rst-ac261bca04c83b35

**Fade Geometry**
Show the bones on top and face other geometry to the back.
The opacity can be controlled with the slider.
Only available in Pose Mode.

Reference anchor: `3dview-overlay-grease-pencil`. ^rst-f8d5785b7cabf5f1

## Grease Pencil

Section anchor. ^rst-4ef76df84f033bf7

These overlays are available when a [Grease Pencil](../../../grease_pencil/index.md) object is selected.

Reference anchor: `bpy.types.View3DOverlay.use_gpencil_onion_skin`. ^rst-b90ce5dd81979913

**Onion Skin**
Show ghosts of the keyframes before and after the current frame.
If [Multiframe](../../../grease_pencil/multiframe.md) is enabled,
ghosts of the selected keyframes are shown instead.
See [Onion Skinning](../../../grease_pencil/properties/onion_skinning.md).

Reference anchor: `bpy.types.View3DOverlay.use_gpencil_onion_skin_active_object`. ^rst-2b9000bf29a2e0c5

**Active Object Only**
Show only the onion skins of the active object.

Reference anchor: `bpy.types.View3DOverlay.use_gpencil_fade_layers`. ^rst-e6c8a7012b4619b3

Reference anchor: `bpy.types.View3DOverlay.gpencil_fade_layer`. ^rst-84eb63683be81140

**Fade Inactive Layers**
Decrease the opacity of all the layers in the object other than the active one.
The opacity factor can be controlled with the slider.

Reference anchor: `bpy.types.View3DOverlay.use_gpencil_fade_objects`. ^rst-e33189fe98152dbf

Reference anchor: `bpy.types.View3DOverlay.gpencil_fade_objects`. ^rst-95dda6087484ac62

**Fade Inactive Objects**
Cover all of the viewport except the active Grease Pencil object with a full color layer to improve visibility
while drawing over complex scenes.

Reference anchor: `bpy.types.View3DOverlay.use_gpencil_fade_gp_objects`. ^rst-0a73c643b2d604d6

**Fade Grease Pencil Objects**
Include or exclude Grease Pencil objects.

Reference anchor: `bpy.types.View3DOverlay.use_gpencil_edit_lines`. ^rst-035888913a69b75e

**Edit Lines **Edit, Sculpt, Weight Paint, or Vertex Paint Modes** **Shift-Q****
Shows a line between points on top of other geometry when editing strokes.

Reference anchor: `bpy.types.View3DOverlay.use_gpencil_multiedit_line_only`. ^rst-41f97892d4caca9b

**Only in Multiframe **Shift-Alt-Q****
When Multiframe is enabled and keyframes other than the current frame are selected,
strokes on those keyframes are displayed as just their edit lines -- the strokes themselves are hidden.
Note that this does not affect Onion Skinning.

**Handles**
Controls the visibility of Bézier curve handles in edit mode.

- :None: Hides all Bézier curve handles, providing an unobstructed view of the curve.
- :Selected: Displays the handles only for selected control points.
- :All: Displays the handles for all control points in the curve.

Reference anchor: `bpy.types.View3DOverlay.use_gpencil_show_directions`. ^rst-f5c864a91b15f5b8

**Stroke Direction **Edit****
Toggle the display of the selected strokes' start points (green) and end points (red) to visualize their direction.

Reference anchor: `bpy.types.View3DOverlay.use_gpencil_show_material_name`. ^rst-6b855b7b76a153b0

**Material Name **Edit****
Show material name next to the selected strokes.

### Vertex Paint
> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/display/overlays.rst#L587).

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/display/overlays.rst#L588).

Reference anchor: `bpy.types.View3DOverlay.gpencil_vertex_paint_opacity`. ^rst-fe6ab9118af19fca

**Vertex Paint Opacity **Vertex Paint****
The opacity of the vertex color overlay in Vertex Paint Mode and Draw Mode.
Note that in Draw Mode, vertex paint is only visible in the *Material Preview*
and *Rendered* shading modes by default. To see it in *Solid* mode, you either
need to use Vertex Paint Mode, or set the [Color](../../../render/workbench/color.md)
shading setting to *Attribute*.

Reference anchor: `bpy.types.View3DOverlay.use_gpencil_grid`. ^rst-5bd6537014f15cbb

### Canvas

Section anchor. ^rst-2d34db344dc33023

Display a grid over the Grease Pencil drawing plane.

Reference anchor: `bpy.types.View3DOverlay.gpencil_grid_opacity`. ^rst-bea69dbf8837ee34

**Canvas Grid Opacity**
The opacity of the grid.

Reference anchor: `bpy.types.View3DOverlay.use_gpencil_canvas_xray`. ^rst-567871c9fd6eb2a8

**Canvas X-Ray**
Objects are drawn behind the canvas grid.

Reference anchor: `bpy.types.View3DOverlay.gpencil_grid_subdivisions`. ^rst-a6e34d382de61637

**Subdivisions**
The number of subdivisions between grid lines.

Reference anchor: `bpy.types.View3DOverlay.gpencil_grid_color`. ^rst-ec4198a5322e48e2

**Grid Color**
The color of the grid lines.

Reference anchor: `bpy.types.View3DOverlay.gpencil_grid_scale`. ^rst-bea1d937dd68b347

**Scale X/Y**
The horizontal/vertical size of the grid.

Reference anchor: `bpy.types.View3DOverlay.gpencil_grid_offset`. ^rst-c5cb9afe626c3a75

**Offset X/Y**
The amount to shift the grid up/down and left/right.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/display/overlays.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/3dview/display/overlays.html)
