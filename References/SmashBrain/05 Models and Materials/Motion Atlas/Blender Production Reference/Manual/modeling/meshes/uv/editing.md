---
title: "Editing UVs"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/uv/editing.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/uv/editing.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/uv/editing.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Editing UVs

Section anchor. ^rst-dcb75824915e81fe

After unwrap, you will likely need to arrange the UV maps,
so that they can be used in texturing or painting. Your goals for editing are:

- Stitch pieces (of UV maps) back together.
- Minimize wasted space in the image.
- Enlarge the faces where you want more detail.
- Re-size/enlarge the faces that are stretched.
- Shrink the faces that are too grainy and have too much detail.

With a minimum of dead space,
the most pixels can be dedicated to giving the maximum detail and fineness to the UV texture.
A UV face can be as small as a pixel (the little dots that make up an image)
or as large as an entire image. You probably want to make major adjustments first,
and then tweak the layout.

## Transform

Section anchor. ^rst-fec899fd6e4337b2

**UI reference**
:Editor:    UV Editor
:Mode:      Edit Mode
:Tool:      **Toolbar → Move, Rotate, Scale, Transform**
:Menu:      **UV → Transform**
- Move **G**
- Rotate **R**
- Scale **S**
- Shear **Shift-Ctrl-Alt-S**

### Axis Locking
Transformations can be locked to an axis by pressing **X** or **Y** after one of the transform tools.
Also, holding the **MMB** will constrain movement to the X or Y axis.

### Vertex Slide

Section anchor. ^rst-c35d3497ecf705a2

**UI reference**
:Mode:      Edit Mode
:Menu:      **UV → Transform → Vertex Slide**
Vertex Slide will transform a vertex along one of its adjacent edges.
Use **Shift-V** to activate tool.
The nearest selected vertex to the mouse cursor will be the control one.
Move the mouse along the direction of the desired edge to specify the vertex position.
Then press **LMB** to confirm the transformation.

**Factor**
Determines the amount of slide performed.
Negative values correspond to slides toward one vertex, while positive ones, refer to the other one.
**Even **E****
By default, the offset value of the vertices is a percentage of the edges length along which they move.
When Even mode is active, the vertices are shifted by an absolute value.
**Flipped **F****
When Flipped is active, vertices move the same distance from adjacent vertices,
instead of moving from their original position.
**Clamp **Alt** or **C****
Toggle clamping the slide within the edge extents.

### Edge Slide

Section anchor. ^rst-eedbcfdd6411a9f5

**UI reference**
:Mode:      Edit Mode
:Menu:      **UV → Transform → Edge Slide**
Slides one or more edges across adjacent faces with a few restrictions involving the selection
of edges (i.e. the selection *must* define a valid loop, see below).

**Factor**
Determines the amount of slide performed.
Negative values correspond to slides toward one face, while positive ones, refer to the other one.
**Even **E****
Forces the edge loop to match the shape of the adjacent edge loop.
You can flip to the opposite vertex using **F**.
**Flipped **F****
When Even mode is active, this flips between the two adjacent edge loops the active edge loop will match.
**Clamp **Alt** or **C****
Toggle clamping the slide within the edge extents.
**Mirror Editing**
Lets you propagate the operation to the symmetrical elements of the mesh (if present, in local X direction).

## Randomize

Section anchor. ^rst-95a1d50317033cb5

**UI reference**
:Editor:    UV Editor
:Mode:      Edit Mode
:Menu:      **UV → Transform → Randomize**
Randomize the scale, rotation and offset of selected UV islands.
The *Randomize Transform* tool in the UV editor works
similar to *Randomize Transform* tool in the 3d view.

**Random Seed**
Changes the random [Seed](../../../glossary/index.md#^rst-02891a3c4b9eeaf5) used by the pseudo-random number generator,
producing a different transform result for each seed value.
**Location**
Amount to randomize location.
**Rotation**
Amount to randomize rotation.
**Scale Even**
Apply the same scale to the U coordinate and V coordinate.
**Scale**
Amount to randomize scale in U and V coordinates.

## Mirror

Section anchor. ^rst-f4c0606ebbed5a29

**UI reference**
:Editor:    UV Editor
:Mode:      Edit Mode
:Menu:      **UV → Mirror**
:Shortcut:  **Ctrl-M**
UVs can be mirrored on the Y axis or the X axis:

- Mirror X
- Mirror Y

You can also use the hotkeys **X** or **Y**,
or hold the **MMB** and drag in the mirror direction.

Reference anchor: `bpy.ops.uv.copy_mirrored_faces`. ^rst-23629c00988d6ea5

### Copy Mirrored UV Coordinates

Section anchor. ^rst-f4d269380efddfe8

**UI reference**
:Editor:    UV Editor
:Mode:      Edit Mode
:Menu:      **UV → Mirror → Copy Mirrored UV Coordinates**
Copies UV coordinates from one side of a symmetrical mesh to the mirrored side.

The operator searches for mirrored vertices across the chosen mesh axis and copies
their UV coordinates to the corresponding selected vertices. This is useful when
working with symmetrical models where UVs only need to be edited on one side.

Only selected vertices are affected.

**Mesh Axis**
Defines the axis used to find mirrored vertices in the mesh.

:-X to +X: Copy UVs from the negative X side to the positive X side.
:-Y to +Y: Copy UVs from the negative Y side to the positive Y side.
:-Z to +Z: Copy UVs from the negative Z side to the positive Z side.
:+X to -X: Copy UVs from the positive X side to the negative X side.
:+Y to -Y: Copy UVs from the positive Y side to the negative Y side.
:+Z to -Z: Copy UVs from the positive Z side to the negative Z side.

**UV Axis**
Defines the UV axis used when mirroring UV coordinates.

- :X: Mirror UV coordinates across the horizontal UV axis.
- :Y: Mirror UV coordinates across the vertical UV axis.

**Precision**
Tolerance used when searching for mirrored vertex pairs.

Higher values allow matching vertices that are slightly offset from perfect symmetry.

Reference anchor: `bpy.ops.uv.snap_selected`. ^rst-8813448e420ab675

Reference anchor: `bpy.ops.uv.snap_cursor`. ^rst-d13105bf250e1792

## Snap

Section anchor. ^rst-bfd7317746d8fa11

**UI reference**
:Editor:    UV Editor
:Mode:      Edit Mode
:Menu:      **UV → Snap**
:Shortcut:  **Shift-S**
Snapping in the UV Editor is similar to
[Snapping in 3D](../../../editors/3dview/controls/snapping.md).
For the snap to pixel options to work an image has to be loaded.

**Selected to Pixels**
Moves selection to nearest pixel. See also *Round to Pixels* below.
**Selected to Cursor**
Moves selection to 2D cursor location.
**Selected to Cursor (Offset)**
Moves selection center to 2D cursor location, while preserving the offset of the vertices from the center.
**Selected to Adjacent Unselected**
Moves selection to adjacent unselected element.

**Cursor to Pixels**
Snaps the cursor to the nearest pixels.
**Cursor to Selected**
Moves the Cursor to the center of the selection.
**Cursor to Origin**
Places the cursor to the location (0, 0, 0).

Reference anchor: `bpy.ops.uv.weld`. ^rst-91b73a011584cf51

## Merge

Section anchor. ^rst-1360d63d6daa9cb6

**UI reference**
:Editor:    UV Editor
:Mode:      Edit Mode
:Menu:      **UV → Merge**
:Shortcut:  **M**
**At Center**
Moves selected UVs to their average position.
**At Cursor**
Moves selection UVs to 2D cursor location.

Reference anchor: `bpy.ops.uv.remove_doubles`. ^rst-7f221ad034f60a81

### By Distance

Section anchor. ^rst-44c0011f5d2922d7

**UI reference**
:Editor:    UV Editor
:Mode:      Edit Mode
:Menu:      **UV → Merge → By Distance**
Merges selected UVs within the specified *Merge Distance*.

**Merge Distance**
Maximum distance between merged vertices.
**Unselected**
Merge selected to other unselected vertices.
**Shared Vertex**
Merge UVs that correspond to the same mesh vertex, even if they have different UV coordinates.

Reference anchor: `bpy.ops.uv.select_split`. ^rst-433c09d0e1280e9c

## Split

Section anchor. ^rst-7b24edbfbfd0d163

**UI reference**
:Editor:    UV Editor
:Mode:      Edit Mode
:Menu:      **UV → Split**
:Shortcut:  **Alt-M**
**Selection **Y****
Splits (disconnects) the selection from the rest of the UV.
The border edge to any non-selected elements are duplicated.

Note that the "copy" is left exactly at the same position as the original,
so you must move it to see it clearly.

Reference anchor: `bpy.ops.uv.rip_move`. ^rst-46dd0e71ae6e9aaa

## Rip Move UVs

Section anchor. ^rst-1e780bdda0c623da

**UI reference**
:Editor:    UV Editor
:Mode:      Edit Mode
:Menu:      **UV → Rip Move UVs**
:Shortcut:  **V**
The *Rip Move UVs* operator separates selected UV elements (vertices, edges, or faces) from connected components,
creating a "rip" in the UV map. After the separation, the selection enters move mode,
allowing precise control over where and how the UV elements are pulled apart.

This is useful for isolating UV islands or unwrapping overlapping elements
without affecting surrounding geometry.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_uv_tools_rip_before.png).
Before.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_uv_tools_rip_after.png).
After.

**Note**
The *Rip Move UV* operator is not compatible with
[Sync Selection](../../../editors/uv/selecting.md#^rst-6bbc1ecc6e73a915).
To use this tool, make sure Sync Selection is disabled in the UV Editor.

**See also**
- [Rip Region Tool](tools/rip.md) -- Modal version of the rip operator.
- Mesh editing [Rip](../editing/vertex/rip_vertices.md#^rst-882e364f15e72514) -- Similar functionality for mesh editing in the 3D Viewport.

## Unwrap

Section anchor. ^rst-73519c3ceb0d4546

**UI reference**
:Editor:    UV Editor
:Mode:      Edit Mode
:Menu:      **UV → Unwrap**
:Shortcut:  **U**
Blender offers several ways of mapping UVs.
The simpler projection methods use formulas that map 3D space onto 2D space,
by interpolating the position of points toward a point, axis or plane through a surface.
The more advanced methods can be used with more complex models, and have more specific uses.

- [bpy.ops.uv.unwrap](../editing/uv.md#^rst-096a8fb178231215)
- [bpy.ops.uv.smart_project](../editing/uv.md#^rst-7be5227c8fb2b963)
- [bpy.ops.uv.lightmap_pack](../editing/uv.md#^rst-2161b2f4a3f9dc17)
- [bpy.ops.uv.follow_active_quads](../editing/uv.md#^rst-93ffdf5ef595cae5)
- [bpy.ops.uv.cube_project](../editing/uv.md#^rst-06cf38b0427ab515)
- [bpy.ops.uv.cylinder_project](../editing/uv.md#^rst-24a6049ea4328f09)
- [bpy.ops.uv.sphere_project](../editing/uv.md#^rst-3f36a4647149b3b8)

Reference anchor: `bpy.ops.uv.pin`. ^rst-6ce6622e05f7d9f5

## Pin & Unpin

Section anchor. ^rst-11dff89d95a94c7b

**UI reference**
:Editor:    UV Editor
:Mode:      Edit Mode
:Menu:      **UV → Pin/Unpin**
:Shortcut:  **P**, **Alt-P**
You can pin UVs so they do not move between multiple unwrap operations.
When Unwrapping a model it is sometimes useful to "Lock" certain UVs,
so that parts of a UV layout stay the same shape, and/or in the same place.
Pinning is done by selecting a UV, then selecting *Pin* from the *UVs* menu,
or the shortcut **P**. You can *Unpin a UV* with the shortcut **Alt-P**.

Pinning is most effective when using the Unwrap method of UV mapping, for organic objects.
An example is when you are modeling a symmetrical object using
the [Mirror Modifier](../../modifiers/generate/mirror.md).
Some of the UVs on the mirror axis may be shared across the mirrored counterparts.
You could pin the UVs that correspond to the midline, then align them on the X axis,
and they will stay in that location.

The sculpting tools, *Pinch* and *Relax*, will not move any pinned UVs. This allows
you to pin the borders, or around interior holes, and gives even more control to the
sculpt tools.

Pinning also works great with the *Live Unwrap* tool. If you pin two or more UVs,
with *Live Unwrap* on, moving or scaling the pinned UVs will interactively unwrap the model.
You can even use the *Grab* sculpting tool to move the pinned UVs.
This helps with fitting a UV island to a certain shape or region.

## Invert Pins

Section anchor. ^rst-6edb622e82fafb6a

**UI reference**
:Editor:    UV Editor
:Mode:      Edit Mode
:Menu:      **UV → Invert Pins**
Pin all unpinned selected UVs and unpin all currently selected pinned UVs.

## Mark/Clear Seams

Section anchor. ^rst-2caadc510afd7491

**UI reference**
:Editor:    UV Editor
:Mode:      Edit Mode
:Menu:      **UV → Mark/Clear Seam**
See [Seams](unwrapping/seams.md).

Reference anchor: `bpy.ops.uv.seams_from_islands`. ^rst-f9670578f483f9c5

## Seams from Islands

Section anchor. ^rst-43d0f7621cab3450

**UI reference**
:Mode:      View mode
:Menu:      **UV → Seams from Islands**
Adds seams at the boundaries of existing UV islands.
This is useful when modifying the UVs of already unwrapped meshes.

Reference anchor: `bpy.ops.uv.pack_islands`. ^rst-8620d4b2aca9e97c

## Pack Islands

Section anchor. ^rst-7802e7aa1dacbee3

**UI reference**
:Editor:    UV Editor
:Mode:      Edit Mode
:Menu:      **UV → Pack Islands**
The *Pack Islands* tool can be used to optimize the UV layout by adjusting existing islands
to efficiently fill the [Texture Space](../../../glossary/index.md#^rst-432f370f7f1bb769). Based on the options selected,
the tool will scale, translate and rotate the islands,
ensuring a specified margin exists between them to maximize the usage of the UV space.
Pinned islands can have additional restrictions applied to customize the packing process even further.

**Shape Method**
The method to use when considering the shape of each island.

**:Exact Shape (Concave):**
Use the complete shape of the island, including filling any holes or concave regions around the island.
**:Boundary Shape (Convex):**
Takes into account the boundary (Convex Hull) of the island.
This method will not place islands inside holes.
- :Bounding Box: Uses the simple bounding box of the island.
**Scale**
Scale the islands to fill the unit square, or pack islands towards the lower left corner.
**Rotate**
Allows the rotation of islands, as well as translation and scaling, to optimize texture usage.
**Rotation Method**
The allowable rotations to use for each island.

**:Any:**
Any rotation which improves the packing is allowed.
**:Axis-aligned:**
The island will first be rotated into a smallest rectangle.
Additional rotation will only be in 90-degree turns.
**:Cardinal:**
Like the four cardinal directions on a compass, North, South, East and West,
only 90-degree turns will be allowed.
**Margin Method**
The method to use when calculating the empty space between islands.

- :Scaled: Use scale of existing UVs to multiply margin.
- :Add: Simple method, just add the margin.
- :Fraction: Precisely specify the fraction of the UV unit square for margin. (Slower than other two methods.)
**Margin**
The scale for the empty space between islands.
**Lock Pinned Islands**
An island which has any of its UVs pinned is considered a *Pinned Island*.
With this option, *Pinned Islands* will be unable to move. The other islands will pack around them.
**Lock Method**
Change the way *Pinned Islands* are packed

- :Scale: The scale of the *Pinned Islands* will not change.
- :Rotation: *Pinned Islands* will not rotate.
- :Rotation and Scale: *Pinned Islands* can translate, but not scale nor rotate.
**Merge Overlapping**
Before the main packing operation, overlapping islands are detected and temporarily combined.
During packing, the relative rotation and position of the merged islands are preserved.
**Pack To**
Determines the final placement of UV islands after completing the packing operation.

- :Closest UDIM: Pack islands to the [UDIM](workflows/udims.md) grid
nearest to the center of the selection.
- :Active UDIM: Pack islands to the active UDIM image tile or, if no image is available,
the UDIM grid tile where the 2D cursor is located.
- :Original bounding box: Find the original bounding box of the selection,
packs the islands, and then moves them back inside the original box.
**:Custom Region:**
Packs islands into a user-defined custom region set with
[bpy.ops.uv.custom_region_set](editing.md#^rst-f04b8f4c3c858fc4).
This allows packing islands into arbitrary UV areas, such as reserved atlas regions,
trim sheet zones, or layout-specific texture slots.
Requires [bpy.types.ToolSettings.use_uv_custom_region](editing.md#^rst-516f6e2fd6582f68) to be enabled.

**Note**
The performance of the *Pack Islands* operator is heavily affected by the options selected,
and sometimes the options can combine in different ways to produce unexpectedly slower results.

The fastest results can be obtained by using the "Bounding Box" shape method and the "Add" margin method.

Although enabling the "Rotate" option slightly impacts performance, it will often enhance efficiency,
making it a good choice to always keep enabled.

However the "Fraction" margin method requires significantly more computation to find the exact scale.
For certain layouts, it may even take up to 10 times longer to complete then using the simpler
"Add" or "Scaled" methods.

Similarly, the "Exact shape" and "Boundary shape" methods are much slower than the simple "Bounding Box" method.

Reference anchor: `bpy.ops.uv.average_islands_scale`. ^rst-15eab91476a0e044

## Average Island Scale

Section anchor. ^rst-c47d138fa40c810b

**UI reference**
:Editor:    UV Editor
:Mode:      Edit Mode
:Menu:      **UV → Average Island Scale**
Using the *Average Island Scale* tool, will scale each
UV island so that they are all approximately the same scale.

**Non-Uniform**
Reduces average texture stretching within islands by scaling the U and V axes independently.
**Shear**
Reduces average texture shearing within islands by shearing the U axis.

Reference anchor: `bpy.ops.uv.arrange_islands`. ^rst-bac8885b4fda4b1b

## Arrange/Align Islands

Section anchor. ^rst-3a5d85e6c705128a

**UI reference**
:Editor:    UV Editor
:Mode:      Edit Mode
:Menu:      **UV → Arrange/Align Islands**
Arranges the selected UV islands along a straight line on the UV grid.
This operator can align islands horizontally or vertically, with customizable
starting positions, alignment reference, sorting order, and spacing.

This is useful for organizing UV layouts, aligning modular texture pieces, or
arranging UDIM tiles consistently.

**Initial Position**
Determines the reference point used to calculate the initial alignment.

- :Bounding Box: Uses the bounding boxes of the selected islands.
- :UV Grid: Aligns islands relative to the UV grid origin (0-1 UV tile).
- :Active UDIM: Aligns islands based on the active UDIM tile.
:2D Cursor: Uses the current position of the 2D cursor as the origin.

**Axis**
The axis along which to arrange UV islands.

- :X: Align UV islands horizontally.
- :Y: Align UV islands vertically.

**Align**
Determines how the islands are aligned relative to each other.

- :Min: Aligns islands by their minimum boundary.
- :Max: Aligns islands by their maximum boundary.
- :Center: Aligns islands by the center of the largest island.
- :None: Keeps each island's original offset and alignment.

**Order**
Specifies how to order the islands along the chosen axis.

- :Largest to Smallest: Sorts islands by area, from largest to smallest.
- :Smallest to Largest: Sorts islands by area, from smallest to largest.
- :Fixed: Keeps the current selection order.

**Margin**
Defines the space between arranged islands, measured in UV units.

Reference anchor: `bpy.ops.uv.custom_region_set`. ^rst-f04b8f4c3c858fc4

## Set User Region

Section anchor. ^rst-ab34fe55f2c40820

**UI reference**
:Editor:    UV Editor
:Mode:      Edit Mode
:Menu:      **UV → Set User Region**
:Shortcut:  **Ctrl-B**
Defines a rectangular region in the UV Editor to be used as a *Custom Region*.

Once defined, this region can be selected as the *Pack To* target in the *Pack Islands* operator
by choosing **Custom Region** and enabling [bpy.types.ToolSettings.use_uv_custom_region](editing.md#^rst-516f6e2fd6582f68).

Reference anchor: `bpy.types.ToolSettings.use_uv_custom_region`. ^rst-516f6e2fd6582f68

## Custom Region

Section anchor. ^rst-baae17765ced076c

**UI reference**
:Editor:    UV Editor
:Mode:      Edit Mode
:Menu:      **UV → Custom Region**
:Shortcut:  **Ctrl-Alt-B**
Enables or disables the use of a *Custom Region* for UV operations such as
[Pack Islands](editing.md#^rst-8620d4b2aca9e97c).

When enabled, the previously defined user region (created using
[bpy.ops.uv.custom_region_set](editing.md#^rst-f04b8f4c3c858fc4)) becomes active and visible in the UV Editor.
This region defines the boundaries where UV islands are packed or manipulated.

Disabling this option restores the default behavior, where UV operations apply to the
standard unit square or the active UDIM tile.

Reference anchor: `bpy.ops.uv.minimize_stretch`. ^rst-ccc0d924ba896a4b

## Minimize Stretch

Section anchor. ^rst-5e5320c65f062b36

**UI reference**
:Editor:    UV Editor
:Mode:      Edit Mode
:Menu:      **UV → Minimize Stretch**
The *Minimize Stretch* tool, reduces UV stretch by minimizing the difference between
the angles in 3D and the angles in UV space.
This operation is similar to the [Relax](tools/relax.md)
tool with the *Geometry* *Method*, but uses a different algorithm.

**Fill Holes**
Just during *minimize stretch*, internal holes will be filled with temporary polygons
to prevent stretching and overlaps of the surrounding UVs.
**Blend**
The fraction between 0 and 1 of the original UVs to blend in once the stretch is minimized.
A blend of 0 is the fully minimized stretch. Blend of 0.5 is halfway between the original UVs
and the minimize stretch UVs.
**Iterations**
More iterations result in smoother UVs, but take longer to process.

Reference anchor: `bpy.ops.uv.stitch`. ^rst-5a3ea0de0a38a07f

## Stitch

Section anchor. ^rst-9a96a0e3daba5156

**UI reference**
:Editor:    UV Editor
:Mode:      Edit Mode
:Menu:      **UV → Stitch**
:Shortcut:  **Alt-V**
The *Stitch* tool, will join selected UVs that share vertices.
You set the tool to limit stitching by distance in the [bpy.ops.screen.redo_last](../../../interface/undo_redo.md#^rst-aef268894086f8e8) panel,
by activating *Use Limit* and adjusting the *Limit Distance*.

Reference anchor: `bpy.ops.uv.align`. ^rst-a00cbc665377e8bf

## Align

Section anchor. ^rst-3798c7f62d8d65b0

**UI reference**
:Editor:    UV Editor
:Mode:      Edit Mode
:Menu:      **UV → Align**
:Shortcut:  **Shift-W**
Moves the selected UV vertices to a line, where that line is specified in different ways by *Axis*.

**Axis**
- :Straighten: Positions UV vertices along the line defined by the endpoints.
- :Straighten X: Positions UV vertices horizontally along the line defined by the endpoints.
- :Straighten Y: Positions UV vertices vertically along the line defined by the endpoints.
- :Align Auto: Positions UV vertices automatically chooses the direction based on which is most alignment already.
- :Align Vertically: Positions UV vertices vertically along the line defined by the midpoint of the selection.
- :Align Horizontally: Positions UV vertices horizontally along the line defined by the midpoint of the selection.

**Position Mode **Align Vertically:** / **Align Horizontally:****
Determines how the final alignment line position is calculated.

- :Mean: Aligns UVs along the average (mean) position of the selection.
- :Minimum: Aligns UVs along the smallest coordinate value.
- :Maximum: Aligns UVs along the largest coordinate value.

Reference anchor: `bpy.ops.uv.align_rotation`. ^rst-fb84648dac537212

## Align Rotation

Section anchor. ^rst-6aabf02a62b827b1

**UI reference**
:Editor:    UV Editor
:Mode:      Edit Mode
:Menu:      **UV → Align Rotation**
The *Align Rotation* tool aligns entire islands to either the U or V axis.

The tool has three different methods of operation.
The different methods specify the source for the alignment,
and also whether to align with both the U and V axes,
or just the V axis alone.

When using the *Auto* method, islands are aligned so that UV edges are aligned
to either the U axis or the V axis. This method works best with quads
and meshes representing organic subjects.

When using the *Edge* method, only the selected edges are considered,
and the islands will be aligned such that the selected edges are aligned
with the V axis. This method works with the selection, so it works best
when a particular edge, or edge loop, needs to be aligned in UV coordinates.

When using the *Geometry* method, the geometry is taken into consideration.
Either the *X* axis, the *Y* axis, or the *Z* axis can be used. Suppose
the *X* axis is chosen. Using this method, edges which have a positive extent
in the *X* axis will be rotated in the UV map so that the edge
extends upwards in the *V* axis.
This method works best to align multiple islands which share some common
geometric property, either in the X, Y or Z axis.

Note that in the *Auto* method, edges can end up aligned either up or down or left or right
depending on the orientation of the island prior to activating the tool.
In the *Edge* method, the alignment of selected edges can be either up
or down in the V axis, whatever is closest to the current orientation of the UV island.
By comparison, in the *Geometry* method, the alignment will always be pointing up in the V axis,
ignoring any previous orientation.

Reference anchor: `bpy.ops.uv.move_on_axis`. ^rst-6ed635b8c2d749b1

## Move on Axis

Section anchor. ^rst-f1eb6f051550950f

**UI reference**
:Editor:    UV Editor
:Mode:      Edit Mode
:Menu:      **UV → Move on Axis**
Moves selected UV coordinates along a chosen axis by a specified distance.
This operator is designed for precise UV adjustments and supports multiple
movement modes. It is especially useful when combined with the number pad keys
for quick directional nudging.

Use the following shortcuts to move UVs directly from the keyboard:

- **Numpad8** / **Numpad2**: Move up or down.
- **Numpad4** / **Numpad6**: Move left or right.

**Type**
The movement unit type.

**:Dynamic:**
Move using the active grid size.
Holding **Ctrl** while pressing a number pad key activates this mode.
**:Pixel:**
Move by pixel increments.
Holding **Shift** while pressing a number pad key activates this mode.
**:UDIM:**
Move by full UV tiles (1.0 UV unit).
Using the number pad keys with no modifying keys uses this mode.

**Axis**
The axis along which to move the UVs.

- :X Axis: Move vertices horizontally.
- :Y Axis: Move vertices vertically.

**Distance**
The distance to move the UVs, measured in the selected unit type.

Reference anchor: `bpy.ops.uv.copy`. ^rst-3c9595ed9db59b39

## Copy UVs

Section anchor. ^rst-d5a3a691052eae27

**UI reference**
:Editor:    UV Editor
:Mode:      Edit Mode
:Menu:      **UV → Copy UVs**
:Shortcut:  **Ctrl-C**
For each selected UV island, the *Copy UVs* tool will copy its topology and UV coordinates into a temporary clipboard
for later use with the *Paste UVs* tool.

**Note**
The *Copy UVs* tool currently uses an internal clipboard which is not shared between instances of blender.

Reference anchor: `bpy.ops.uv.paste`. ^rst-4f95a7bce307428e

## Paste UVs

Section anchor. ^rst-ea70778a2ffd3ad8

**UI reference**
:Editor:    UV Editor
:Mode:      Edit Mode
:Menu:      **UV → Paste UVs**
:Shortcut:  **Ctrl-V**
For each selected UV island, the *Paste UVs* tool will attempt to match the topology of an island stored in the
internal clipboard. If a match is found, the UVs stored in the clipboard for the original island will be pasted
onto the currently selected island.

For example, if a triangle attached to a quad attached to a quad is in the clipboard, then a different triangle
<=> quad <=> quad is selected, then the topologies match, and the UVs will be pasted over the current selection.

For best results, you may want to use the Rip tool, or **UV > Split > Selection**, prior to using
*Paste UVs*.

Reference anchor: `bpy.ops.uv.hide`. ^rst-8988fc08c0a92d2e

Reference anchor: `bpy.ops.uv.reveal`. ^rst-1ebbbeacd02ff246

## Show/Hide Faces

Section anchor. ^rst-f40eb48dc887806c

**UI reference**
:Editor:    UV Editor
:Mode:      Edit Mode
:Menu:      **UV → Show/Hide Faces**
- Reveal Hidden **Alt-H**
- Hide Selected **H**
- Hide Unselected **Shift-H**

Reference anchor: `bpy.ops.uv.export_layout`. ^rst-6debf3c85ad16d59

## Export UV Layout

Section anchor. ^rst-8ea43d7274462b8d

**UI reference**
:Editor:    UV Editor
:Mode:      Edit Mode
:Menu:      **UV → Export UV Layout**
When painting textures in an external application, it is often useful to have
a reference image showing the UV layout of the mesh.
The *Export UV Layout* operator saves the current UV map as an image that can
be used as a guide while painting textures.

The exported image contains lines representing the UV edges within the
standard UV Editor grid (the `0-1` UV space).
Edges outside this range will not appear in the exported image.

By default, only UV faces selected in the *3D Viewport* are exported.
Selections made only in the UV Editor are ignored.

The exported image can be opened in a painting application and used as a
transparent overlay while creating textures. Once the texture is finished,
it can be imported back into Blender and used in a material.

For more information on using images as textures, see
[Image Textures](../../../render/materials/legacy_textures/types/image_movie.md).

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/addons_import-export_mesh-uv-layout_uv-editor.png).
> Figure option: :width: 320px
A UV layout in the UV Editor.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/addons_import-export_mesh-uv-layout_export.png).
> Figure option: :width: 320px
The exported layout used as a guide in a painting application.

### Properties

Section anchor. ^rst-ed91a9c10e30aab3

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/addons_import-export_mesh-uv-layout_export-panel.png).
Export options.

**All UVs**
Export all UVs instead of only the faces selected in the 3D Viewport.

**Export Tiles**
Controls which UV tiles are exported.

- :None: Export only UVs in the [0, 1] range.
- :UDIM: Export tiles in the UDIM numbering scheme: [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/uv/editing.rst).
- :UVTILE: Export tiles in the UVTILE numbering scheme: [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/uv/editing.rst).

**Modified**
Export the UVs from the evaluated mesh with modifiers applied.

**Format**
The file format used for the export: `PNG`, `EPS`, or `SVG`.

**Size**
The resolution of the exported image in pixels.

**Fill Opacity**
Sets the opacity of the face fill in the exported image.

## Proportional Editing

Section anchor. ^rst-26dae577c7413d0a

**UI reference**
:Editor:    UV Editor
:Mode:      Edit Mode
:Header:    **Proportional Editing**
:Menu:      **UV → Proportional Editing**
:Shortcut:  **O**
Proportional Editing is available in UV editing. The controls are the same as in the 3D Viewport.
See [Proportional Editing in 3D](../../../editors/3dview/controls/proportional_editing.md)
for a full reference.

## UV Options

Section anchor. ^rst-f64eb81ac28d129f

**UI reference**
:Editor:    UV Editor
:Mode:      Edit Mode
:Menu:      **UVs**
Reference anchor: `bpy.types.SpaceUVEditor.use_live_unwrap`. ^rst-a19956324574d948

**Live Unwrap**
Continuously unwraps the selected UV islands while transforming pinned vertices.
Note, this is different than the [Live Unwrap](../tools/tool_settings.md#^rst-8a0d248c84e0a6fa)
option in the 3D Viewport.

Reference anchor: `bpy.types.SpaceUVEditor.pixel_round_mode`. ^rst-ebe24ac439ef57c5

**Round to Pixels**
During UV transforms, you can use Round to Pixels to help with matching features in the image
or ensure your UVs have precise horizontal, vertical or diagonal alignment.

Note that Round to Pixels is applied after any snapping modes.

- :Disabled: UVs will not be rounded.
**:Corner:**
Will force the UVs to round to the corner of the nearest pixel of an image if loaded.
**:Center:**
Will force the UVs to round to the center of the nearest pixel of an image if loaded.

Reference anchor: `bpy.types.SpaceUVEditor.lock_bounds`. ^rst-481bbad3b9f3e8d6

**Constraining to Image Bounds**
For standard textures, this option prevents UVs from being moved outside the 0 to 1 UV range.
For [UDIMs](workflows/udims.md) textures,
this option prevents UVs from being moved outside the nearest UDIM tile.

## 3D Viewport

Section anchor. ^rst-71d245b1f607228e

Reference anchor: `bpy.ops.mesh.uvs_rotate`. ^rst-a37761aa13868feb

### Rotate UVs

Section anchor. ^rst-2b2d8c1ed00afc3f

**UI reference**
:Editor:    3D Viewport
:Mode:      Edit Mode
:Menu:      **Face → Face Data → Rotate UVs**
The orientation of the UV texture is defined by each face.
If the image is, for example, upside down or laying on its side,
use the **Face → Rotate UVs** (in the 3D Viewport in Face Select mode)
menu to rotate the UVs per face in 90-degree turns.

Reference anchor: `bpy.ops.mesh.uvs_reverse`. ^rst-180a23908863a365

### Reverse UVs

Section anchor. ^rst-1c8c059ffa748fee

**UI reference**
:Editor:    3D Viewport
:Mode:      Edit Mode
:Menu:      **Face → Face Data → Reverse UVs**
The **Face → Reverse UVs** tool mirrors the UVs per face,
which flips the image over, showing you the image reversed.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/uv/editing.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/uv/editing.html)
