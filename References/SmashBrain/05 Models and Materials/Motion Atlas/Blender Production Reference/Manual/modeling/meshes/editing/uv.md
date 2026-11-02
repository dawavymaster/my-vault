---
title: "UV Operators"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/editing/uv.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/uv.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/uv.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# UV Operators

Section anchor. ^rst-9fb446dca84ed505

Blender offers several ways of mapping UVs, going from simple ones that merely project the
mesh's vertices onto a plane to more advanced ones.

Reference anchor: `bpy.ops.uv.unwrap`. ^rst-096a8fb178231215

## Unwrap

Section anchor. ^rst-b923dbf4deeb267a

**UI reference**
:Editor:    3D Viewport
:Mode:      Edit Mode
:Menu:      **UV → Unwrap Angle Based, Unwrap Conformal, Unwrap Minimum Stretch**
:Shortcut:  **U**
**UI reference**
:Editor:    UV Editor
:Mode:      Edit Mode
:Menu:      **UV → Unwrap → Unwrap Angle Based, Unwrap Conformal, Unwrap Minimum Stretch**
:Shortcut:  **U**
Cuts the selected faces along their [seams](../uv/unwrapping/seams.md),
flattens them, and lays them out on the UV map. Previously existing UV coordinates are overwritten.
Useful for organic shapes.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_uv_unwrap-example.png).
> Figure option: :width: 420px
Result of unwrapping Suzanne.

### Options

Section anchor. ^rst-4425f2e0ee81e718

The [bpy.ops.screen.redo_last](../../../interface/undo_redo.md#^rst-aef268894086f8e8) panel allows fine control over how the mesh is unwrapped:

**Method**
**:Angle Based:**
Uses Angle Based Flattening (ABF). This method gives a good 2D representation of a mesh.
**:Conformal:**
Uses Least Squares Conformal Mapping (LSCM).
This usually results in a less accurate UV mapping than Angle Based, but performs better on simpler objects.
**:Minimum Stretch:**
Uses Scalable Locally Injective Mapping (SLIM). This tries to minimize distortion for both areas and angles.
**Fill Holes**
Virtually fill holes in the mesh before unwrapping, to better avoid overlaps and preserve symmetry.
**Use Subdivision Surface**
Use the new vertex positions that were calculated by the [Subdivision Surface Modifier](../../modifiers/generate/subdivision_surface.md)
(rather than the original positions from before any modifiers are run).
**Original Bounds**
Unwrap islands into their original bounds instead of re-packing.
**Correct Aspect**
Adjusts the UV mapping to account for the aspect ratio of the image associated with the material.
This ensures that UVs are scaled correctly when unwrapping onto non-square textures.

For this option to work, the mesh must have a material with an
[Image Texture node](../../../render/shader_nodes/textures/image.md), and this node must be selected in the
[Shader Editor](../../../editors/shader_editor.md).
**Iterations **Minimum Stretch****
Number of iterations for the *Minimum Stretch* method, where each iteration reduces the distortion further.
**No Flip **Minimum Stretch****
Disallow flipping faces. Allowing it sometimes results in less distortion when there are [pins](../uv/editing.md#^rst-6ce6622e05f7d9f5).
**Importance Weights **Minimum Stretch****
Lets you specify a vertex group to manually influence the size of certain faces in the UV map.
Faces around high-weight vertices will take up more space in the UV map than ones around low-weight vertices.

When enabling this option, two more appear:

**Weight Group**
The name of the vertex group to use.
**Weight Factor**
A global factor to multiply all the weights by. A bigger number will result in a more exaggerated
difference between high-weight and low-weight areas.
**Margin Method**
The meaning of the *Margin* parameter, which determines the size of the empty space between UV islands.

**Scaled**
The *Margin* is a more or less arbitrary measure with no direct relation to the sizes of the UV islands or
the texture.
**Add**
As above, but without the internally calculated scaling factor.
**Fraction**
The *Margin* is a fraction of the UV bounds. This means that, if you have a 1024x1024 texture and
set the *Margin* to 1/1024, each UV island will have a margin of 1 pixel around it (and islands will
be no closer than 2 pixels to each other).
**Margin**
How much empty space to leave between islands. Controlled by *Margin Method*.

Reference anchor: `bpy.ops.uv.smart_project`. ^rst-7be5227c8fb2b963

## Smart UV Project

Section anchor. ^rst-5eaa27f05b1bcc27

**UI reference**
:Editor:    3D Viewport, UV Editor
:Mode:      Edit Mode
:Menu:      **UV → Unwrap → Smart UV Project**
:Shortcut:  **U**
Examines the angles between the selected faces, cuts them along any sharp edges, then projects each separated group
of faces along its average normal and lays it out on the UV map. You can also set up
[seams](../uv/unwrapping/seams.md) for additional cutting. This is a good method for, say,
mechanical objects or architecture.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_uv_smart-project.png).
Smart UV project on a truncated pyramid.

### Options

Section anchor. ^rst-3a5e8ce4e7e7af76

The [bpy.ops.screen.redo_last](../../../interface/undo_redo.md#^rst-aef268894086f8e8) panel allows fine control over how the mesh is unwrapped:

**Angle Limit**
The maximum allowed angle between the normals of adjacent faces before they're split off from each other.
A low limit will create lots of small UV islands with little distortion, while a high limit will create
a few large islands with potentially more distortion.
**Margin Method**
The meaning of the *Island Margin* parameter, which determines the size of the empty space between UV islands.

**Scaled**
The *Island Margin* is a more or less arbitrary measure with no direct relation to the sizes of the
UV islands or the texture.
**Add**
As above, but without the internally calculated scaling factor.
**Fraction**
The *Island Margin* is a fraction of the UV unit square. This means that, if you have a 1024x1024
texture and set the *Island Margin* to 1/1024, each UV island will have a margin of 1 pixel around it
(and islands will be no closer than 2 pixels to each other).
**Rotation Method**
**Axis-aligned**
Automatically rotate to avoid wasting space.
**Axis-aligned (Horizontal)**
Rotate islands to be aligned horizontally.
**Axis-aligned (Vertical)**
Rotate islands to be aligned vertically.
**Island Margin**
How much empty space to leave between islands. Controlled by *Margin Method*.
**Area Weight**
With a value of 0, the projection vector of each face group is simply the average of its face normals.
With a value of 1, it's an average that's weighted using the faces' areas. Other values blend between the two.
**Correct Aspect**
Adjusts the UV mapping to account for the aspect ratio of the image associated with the material.
This ensures that UVs are scaled correctly when unwrapping onto non-square textures.

For this option to work, the mesh must have a material with an
[Image Texture node](../../../render/shader_nodes/textures/image.md), and this node must be selected in the
[Shader Editor](../../../editors/shader_editor.md).
**Scale to Bounds**
Stretches the resulting UV map to fill the complete texture.

Reference anchor: `bpy.ops.uv.lightmap_pack`. ^rst-2161b2f4a3f9dc17

## Lightmap Pack

Section anchor. ^rst-e826f6eb000a9c4d

**UI reference**
:Editor:    3D Viewport, UV Editor
:Mode:      Edit Mode
:Menu:      **UV → Unwrap → Lightmap Pack**
:Shortcut:  **U**
Places each selected face separately on the UV map. Lightmaps are commonly used for baking lighting information
into a texture for use in realtime rendering -- as such, they prioritize using as much of the texture as possible,
typically resulting in a disconnected and distorted UV map that would be unsuitable for manual texturing work.

### Options

Section anchor. ^rst-e2ccecf538497ae9

The [bpy.ops.screen.redo_last](../../../interface/undo_redo.md#^rst-aef268894086f8e8) panel allows fine control over how the mesh is unwrapped:

**Selection**
**Selected Faces**
Only unwraps the selected faces.
**All Faces**
Unwraps the whole mesh.
**Share Texture Space**
You can use [3dview-multi-object-mode](../../../editors/3dview/modes.md#^rst-0ddcfe7539cf1302) to generate UV maps for multiple meshes at the same time.
When *Share Texture Space* is enabled, the UV maps won't overlap each other,
so that you can later use the same lightmap texture for all the meshes.
**New UV Map**
Creates a new UV map instead of overwriting the currently selected one. See [uv-maps-panel](../uv/uv_texture_spaces.md#^rst-0192a80ca8874779).
**Pack Quality**
Higher values result in a UV map that wastes less space (but also takes longer to calculate).
**Margin**
How much empty space to leave between the faces in the UV map.

Reference anchor: `bpy.ops.uv.follow_active_quads`. ^rst-93ffdf5ef595cae5

## Follow Active Quads

Section anchor. ^rst-ae21878de65866ea

**UI reference**
:Editor:    3D Viewport, UV Editor
:Mode:      Edit Mode
:Menu:      **UV → Unwrap → Follow Active Quads**
:Shortcut:  **U**
Starts from the active quad and recursively attaches its neighboring, selected mesh quads to its
pre-existing UV quad. Non-quad faces are ignored.

**Note**
Because the active quad's UV layout is left unchanged, you'll typically want to make sure it has the
same shape in the UV map as on the mesh before running this unwrap (e.g. by running another type of
unwrap on just that face). Otherwise, the distortion will spread to all the other faces.

**Note**
The resulting UV map may go out of bounds. You can fix this by manually scaling it down
or by using [bpy.ops.uv.pack_islands](../uv/editing.md#^rst-8620d4b2aca9e97c).

### Options

Section anchor. ^rst-84b747d9cf590369

The [bpy.ops.screen.redo_last](../../../interface/undo_redo.md#^rst-aef268894086f8e8) panel allows fine control over how the mesh is unwrapped:

**Edge Length Mode**
How to calculate the lengths of the UV edges for the newly attached quads.

**Even**
Give each new UV edge the same length as the UV edge it's extending,
regardless of its length on the mesh.
**Length**
Give each new UV edge a length that's proportional to its length on the mesh.
**Length Average**
Give each new UV edge a length that's proportional to the average edge length
in its [edge ring](../selecting/loops.md#^rst-2d63f90620dc21e6) on the mesh.

Reference anchor: `bpy.ops.uv.cube_project`. ^rst-06cf38b0427ab515

## Cube Projection

Section anchor. ^rst-70a5e101b6af6d8b

**UI reference**
:Editor:    3D Viewport, UV Editor
:Mode:      Edit Mode
:Menu:      **UV → Unwrap → Cube Projection**
:Shortcut:  **U**
Projects each selected face onto the most suitable side of a virtual cube,
then places all these sides in the UV map, overlapping each other.
If you don't want them to overlap, you can use [bpy.ops.uv.pack_islands](../uv/editing.md#^rst-8620d4b2aca9e97c).

The cube is centered on the [Transform Pivot Point](../../../editors/3dview/controls/pivot_point/index.md)
and aligned to the mesh's local axes.

### Options

Section anchor. ^rst-6baa49bb40849c8d

The [bpy.ops.screen.redo_last](../../../interface/undo_redo.md#^rst-aef268894086f8e8) panel allows fine control over how the mesh is unwrapped:

**Cube Size**
The size of the cube to project onto.
**Correct Aspect**
Adjusts the UV mapping to account for the aspect ratio of the image associated with the material.
This ensures that UVs are scaled correctly when unwrapping onto non-square textures.

For this option to work, the mesh must have a material with an
[Image Texture node](../../../render/shader_nodes/textures/image.md), and this node must be selected in the
[Shader Editor](../../../editors/shader_editor.md).
**Clip to Bounds**
Moves any out-of-bounds UVs to the nearest border.
**Scale to Bounds**
Stretches the resulting UV map to fill the complete texture.

Reference anchor: `bpy.ops.uv.cylinder_project`. ^rst-24a6049ea4328f09

## Cylinder Projection

Section anchor. ^rst-39146a5166d2d5b4

**UI reference**
:Editor:    3D Viewport, UV Editor
:Mode:      Edit Mode
:Menu:      **UV → Unwrap → Cylinder Projection**
:Shortcut:  **U**
Projects the selected faces onto a virtual cylinder, then unrolls that cylinder.
The cylinder is centered on the [Transform Pivot Point](../../../editors/3dview/controls/pivot_point/index.md),
which is normally the averaged-out position of the selected faces; however, you
can also move it to a different place using e.g. the [3D Cursor](../../../editors/3dview/3d_cursor.md).

### Options

Section anchor. ^rst-73c6d5e1d9d04417

The [bpy.ops.screen.redo_last](../../../interface/undo_redo.md#^rst-aef268894086f8e8) panel allows fine control over how the mesh is unwrapped:

**Direction, Align**
The direction of the cylinder's central axis.

**View on Equator**
Use an axis that's perpendicular to the viewing direction in the 3D Viewport.
If *Align* is *Polar ZX*, use the vertical axis of the viewing plane;
if it's *Polar ZY*, use the horizontal one.
**View on Poles**
Use an axis that's parallel to the viewing direction in the 3D Viewport.
Depending on *Align*, the cylinder will be rotated by 90° around its axis and the
UV map will be shifted horizontally by a quarter.
**Align to Object**
Use the object's local Z axis.
Depending on *Align*, the cylinder will be rotated by 90° around its axis and the
UV map will be shifted horizontally by a quarter.
**Pole**
How to handle vertices that lie on the cylinder's central axis.

**Pinch**
Place all UV versions of the vertex at the same U coordinate.
This tends to result in heavily distorted UV faces.
**Fan**
Place each UV version of the vertex at a U coordinate that minimizes distortion.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_uv_unwrap-pole.png).
Unwrapping the top of a dome.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_uv_unwrap-pinch.png).
Pole set to Pinch.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_uv_unwrap-fan.png).
Pole set to Fan.

**Preserve Seams**
Cut the mesh along its seams before projecting.
**Radius**
Half the height of the cylinder (i.e. *not* its radius; we're only using the cylinder
for projection, so its radius doesn't matter).
**Correct Aspect**
Adjusts the UV mapping to account for the aspect ratio of the image associated with the material.
This ensures that UVs are scaled correctly when unwrapping onto non-square textures.

For this option to work, the mesh must have a material with an
[Image Texture node](../../../render/shader_nodes/textures/image.md), and this node must be selected in the
[Shader Editor](../../../editors/shader_editor.md).
**Clip to Bounds**
Moves any out-of-bounds UVs to the nearest border.
**Scale to Bounds**
Stretches the resulting UV map to fill the complete texture.

Reference anchor: `bpy.ops.uv.sphere_project`. ^rst-3f36a4647149b3b8

## Sphere Projection

Section anchor. ^rst-f5083fb71eb36d63

**UI reference**
:Editor:    3D Viewport, UV Editor
:Mode:      Edit Mode
:Menu:      **UV → Unwrap → Sphere Projection**
:Shortcut:  **U**
Projects the selected faces onto a virtual sphere, then flattens that sphere
much like a world map: the latitude lines vertical and the longitude lines
evenly spaced. This is useful for texturing spherical shapes such as eyes or planets.

The sphere is centered on the [Transform Pivot Point](../../../editors/3dview/controls/pivot_point/index.md),
which is normally the averaged-out position of the selected faces; however, you
can also move it to a different place using e.g. the [3D Cursor](../../../editors/3dview/3d_cursor.md).

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_uv_sphere-projection.png).
Using an equirectangular image with a Sphere Projection.

### Options

Section anchor. ^rst-b6bbf9526a7d5f2a

The [bpy.ops.screen.redo_last](../../../interface/undo_redo.md#^rst-aef268894086f8e8) panel allows fine control over how the mesh is unwrapped:

**Direction, Align**
The direction of the sphere's vertical axis.

**View on Equator**
Use an axis that's perpendicular to the viewing direction in the 3D Viewport.
If *Align* is *Polar ZX*, use the vertical axis of the viewing plane;
if it's *Polar ZY*, use the horizontal one.
**View on Poles**
Use an axis that's parallel to the viewing direction in the 3D Viewport.
Depending on *Align*, the sphere will be rotated by 90° around its vertical axis
and the UV map will be shifted horizontally by a quarter.
**Align to Object**
Use the object's local Z axis.
Depending on *Align*, the sphere will be rotated by 90° around its vertical axis
and the UV map will be shifted horizontally by a quarter.
**Pole**
How to handle vertices that lie on the sphere's vertical axis.
(See [bpy.ops.uv.cylinder_project](uv.md#^rst-24a6049ea4328f09) for an example.)

**Pinch**
Place all UV versions of the vertex at the same U coordinate.
This tends to result in heavily distorted UV faces.
**Fan**
Place each UV version of the vertex at a U coordinate that minimizes distortion.
**Preserve Seams**
Cut the mesh along its seams before projecting.
**Correct Aspect**
Adjusts the UV mapping to account for the aspect ratio of the image associated with the material.
This ensures that UVs are scaled correctly when unwrapping onto non-square textures.

For this option to work, the mesh must have a material with an
[Image Texture node](../../../render/shader_nodes/textures/image.md), and this node must be selected in the
[Shader Editor](../../../editors/shader_editor.md).
**Clip to Bounds**
Moves any out-of-bounds UVs to the nearest border.
**Scale to Bounds**
Stretches the resulting UV map to fill the complete texture.

Reference anchor: `bpy.ops.uv.project_from_view`. ^rst-094504c50bb781e4

## Project from View

Section anchor. ^rst-c65d9f9bb5314c11

**UI reference**
:Editor:    3D Viewport
:Mode:      Edit Mode
:Menu:      **UV → Project from View**
:Shortcut:  **U**
Projects the selected faces onto the view plane. The UV map essentially becomes a wireframe picture
of the mesh, taken in the 3D Viewport at the current viewing angle. Use this option if you are using a picture
of a real object as a texture. You will get stretching in areas where the model recedes away from you.

### Options

Section anchor. ^rst-ce5c913159fdb73b

The [bpy.ops.screen.redo_last](../../../interface/undo_redo.md#^rst-aef268894086f8e8) panel allows fine control over how the mesh is unwrapped:

**Orthographic**
Use an [Orthographic](../../../editors/3dview/navigate/projections.md#^rst-6cb9e13b226aef20) projection instead of Perspective.
**Camera Bounds**
Map the borders of the image that would be rendered through the current camera to the borders of the UV map.
This option only has an effect when viewing the scene through the camera;
see [bpy.ops.view3d.view_camera](../../../editors/3dview/navigate/camera_view.md#^rst-c2b8cfa5cd7f00cc).
**Correct Aspect**
Adjusts the UV mapping to account for the aspect ratio of the image associated with the material.
This ensures that UVs are scaled correctly when unwrapping onto non-square textures.

For this option to work, the mesh must have a material with an
[Image Texture node](../../../render/shader_nodes/textures/image.md), and this node must be selected in the
[Shader Editor](../../../editors/shader_editor.md).
**Clip to Bounds**
Moves any out-of-bounds UVs to the nearest border.
**Scale to Bounds**
Stretches the resulting UV map to fill the complete texture.

## Project from View (Bounds)

Section anchor. ^rst-d15412ec52d9391a

**UI reference**
:Editor:    3D Viewport
:Mode:      Edit Mode
:Menu:      **UV → Project from View (Bounds)**
:Shortcut:  **U**
The same as [bpy.ops.uv.project_from_view](uv.md#^rst-094504c50bb781e4), but with *Scale to Bounds* activated by default.

Reference anchor: `bpy.ops.uv.reset`. ^rst-2c91166ce1883cfb

## Reset

Section anchor. ^rst-75f9cf838f89f28f

**UI reference**
:Editor:    3D Viewport, UV Editor
:Mode:      Edit Mode
:Menu:      **UV → Reset**
:Shortcut:  **U**
Resets the UV layout of each selected face to fill the whole UV area.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/uv.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/editing/uv.html)
