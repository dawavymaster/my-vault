---
title: "Expand"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: sculpt_paint/sculpting/editing/expand.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/editing/expand.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/editing/expand.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.ops.sculpt.mask_expand`. ^rst-bb2f18bf9ba7bc0a

Reference anchor: `bpy.ops.sculpt.expand`. ^rst-f15e772ad955a391

# Expand

Section anchor. ^rst-b38b881a1b68554c

This is a multi-purpose modal operator to intuitively create and edit masks/face sets.
When executed, it uniformly expand outwards a pattern from the vertex under the cursor.

**Note**
These operators are meant to be used interactively through the shortcut.

There is also a [full showcase of the Expand features and use cases ](https://www.youtube.com/watch?v=XT7h6lmE5bc).

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_sculpting_expand_example.png).
A preview of *Expand Mask by Topology*

## Expand Mask by Topology

Section anchor. ^rst-a3ddcfaa57e3f40a

**UI reference**
:Mode:      Sculpt Mode
:Menu:      **Mask → Expand Mask by Topology**
:Shortcut:  **Shift-A**
Expands a mask from the active vertex.

### Usage

Section anchor. ^rst-1c480889bbca7bf8

**Mask from A to B**
Start the operator and expand a mask from an origin to your mouse cursor distance.
Then confirm with **LMB** or **Return**

By default the expansion will use a *Geodesic* falloff **1**
to create perfectly accurate distances along the surfaces.
Use other falloff types via **2**, **3** & **4** to expand via
triangles, whole faces or scene distances instead.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_sculpting_expand_falloff_example.png).
The typical result when using the *Diagonals* falloff to expand along the quads of the face.

Start Expand while pointing at an open boundary to expand from the entire boundary loop.
This will always use the *Topology* falloff mode.

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/editing/expand.rst#L52).

**Fill Connected Meshes**
Move your cursor outside of the boundaries of the mesh to mask the entire connected mesh.
This can be done repeatedly to quickly mask separate meshes.

**Fill Face Sets**
Hold **Ctrl** to snap to face sets under your cursor and fill them.
Any face set that was already fully covered in the expansion will be filled as well.

**Automatically Set Transform Pivot**
While using any Transform tool, the pivot point
will automatically snap the border of an Expand result.
This way areas (Like limbs) can be masked and then immediately rotated or otherwise transformed.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_sculpting_expand_auto_pivot.png).
**Pattern Creation**
The different falloff types can be used for circular, triangular and square patterns.
More loops can also be added/removed via **W** & **Q** to repeat the pattern across the mesh.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_sculpting_expand_pattern1.png).
An example of using expand with mirror options,
loops and a recursion to create wood carving patterns.

**Tip**
[Mirror options](../tool_settings/symmetry.md)
can also be combined with the expansion.

Linear gradients **G** or brush falloff gradients **B** will help to add slanted surfaces
to the patterns.

A "Recursions" with **R** or **Alt-R** will start
a new expansion along the border of the current expansion.
Doing this multiple times, can help for increasingly random patterns
or advanced pattern creation.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_sculpting_expand_pattern2.png).
An example of using loops and gradients with multiple expanded masks.

**Tip**
Remember that Expand only affects visible geometry.
So if a pattern should only be created on a part of the mesh,
[hide](sculpt.md) the other geometry first.

Use the [Mesh Filter](../tools/mesh_filter.md)
to deform the geometry and the [Color Filter](../tools/color_filter.md)
to add colors, to apply the patterns on the sculpt.

**Expanding Textures**
Textures can be used to affect the shape and gradients of the expanded mask.
This feature can be combined with loops and recursion to create unique results.

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/editing/expand.rst#L110).

To use a texture, you need to assign it to your currently active brush in the
[Texture](../../brush/texture.md) Brush Settings. The texture can be edited/created
in the [Texture Properties](../../../render/materials/legacy_textures/index.md).

**Note**
This texture only works when the [Mapping](../../brush/texture.md#^rst-5dcadf79f0225ccc) is set to *3D*.

Use **Y** and **T** to increase or decrease the affect the texture has on the edge of the mask.

### Controls

Section anchor. ^rst-d6564216497b85cd

- :Invert: **F**
Flips between expanding a positive mask (value of one) or a negative mask (value of zero).
In the case of face sets, this option flips between including areas inside the masked area
or areas outside the masked area.
> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/editing/expand.rst#L130).

- :Toggle Preserve State: **E**
Accumulate the new mask on top of the previous one or replace it.
For Face Sets, this will toggle between creating Face Sets boundaries
or replacing the existing Face Sets.
- :Move Origin: **Spacebar**
Moves the initial vertex used for calculating the falloff.
> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/editing/expand.rst#L137).

- :Geodesic Falloff: **1**
Uses a falloff based on the [Geodesic](../../../glossary/index.md#^rst-bcada5d2740ae6bc) distances from the edge boundary to the active vertex.
- :Topology Falloff: **2**
Uses a falloff based on a flood fill using edges.
- :Diagonals Falloff: **3**
Uses a falloff based on a flood fill using polygon diagonals and edges.
- :Spherical Falloff: **4**
Uses a falloff based on the Euclidean distances from the edge boundary to the active vertex.
> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/editing/expand.rst#L146).

- :Toggle Gradient: **G**
Enables linear gradient of values from the origin to the current active vertex.
- :Toggle Brush Gradient: **B**
Similar to linear gradient but uses the current brush [Falloff](../../brush/falloff.md)
to define the shape of the falloff.
> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/editing/expand.rst#L152).

- :Geodesic Recursive Step: **R**
Start a new expansion with a [Geodesic](../../../glossary/index.md#^rst-bcada5d2740ae6bc) falloff from the boundary of the current falloff.
- :Topology Recursive Step: **Alt-R**
Start a new expansion with a topology falloff from the boundary of the current falloff.
> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/editing/expand.rst#L157).

- :Snap Expanded to Face Sets: **Ctrl**
Isolates the expanded region to the boundary of the face set under the cursor.
- :Loop Count Increase: **W**
Increase the number of loops or iterations the operator is run;
using four loops will split the mask into four parts.
- :Loop Count Decrease: **Q**
Decrease the number of loops or iterations the operator is run;
using four loops will split the mask into four parts.
> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/editing/expand.rst#L166).

- :Texture Distortion Increase: **Y**
Increases the falloff distance when using a texture to distort the mask shape.
- :Texture Distortion Decrease: **T**
Decreases the falloff distance when using a texture to distort the mask shape.
> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/editing/expand.rst#L171).

## Expand Mask by Normals

Section anchor. ^rst-0170263db4b962a6

**UI reference**
:Mode:      Sculpt Mode
:Menu:      **Mask → Expand Mask by Normals**
:Shortcut:  **Shift-Alt-A**
Expand a mask, following the curvature of the surface.
This operator uses the same internal operator as [bpy.ops.sculpt.expand](expand.md#^rst-f15e772ad955a391)
meaning all the shortcuts and functionality works the same as that tool.

This operator is especially useful for hard surface sculpting.

**Tip**
If one expansion does not properly fill the entire desired surface,
use the operator repeatedly with a different starting point.

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/editing/expand.rst#L194).

**Note**
Using any of the Falloff shortcuts **1-4**
will replace the curvature falloff of this operator.

Reference anchor: `face_set_expand`. ^rst-9eab899ad7e6f437

## Expand Face Set by Topology

Section anchor. ^rst-6c796c524e657836

**UI reference**
:Mode:      Sculpt Mode
:Menu:      **Face Sets → Expand Face Set by Topology**
:Shortcut:  **Shift-W**
Expands a face set from the active vertex.
This operator uses the same internal operator as [bpy.ops.sculpt.expand](expand.md#^rst-f15e772ad955a391)
meaning all the hotkeys and functionality works the same as that tool,
with the gradient features as the exception.

### Usage

Section anchor. ^rst-d9a41a49879c5136

**Saving Masks**
Expanding Face Sets has all the same use cases as expanding masks.
The advantage for this one is that they will be saved for repeated usage.
Face sets can be filled any time with a mask,
so assigning areas face sets will save you time.
(And of course face sets can be used to
[hide face sets](sculpt.md))

**Pivot Points for Pose Brush**
When using the [Pose Brush](../brushes/pose.md) it is most predictable when using it with
Face Sets to define the face set boundaries as pivot point locations.
Face Sets can be expanded from a point or from a boundary between hidden face sets
to create them quickly.
Alternatively [Grow/Shrink Face Sets](face_sets.md#^rst-71e40b7d36871a4e)
or use the [Expand Active Face Set](expand.md#^rst-010db9187f1a2a79) to dynamically grow/shrink them.

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/editing/expand.rst#L237).

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/editing/expand.rst#L238).

**Cloth Sculpting**
Tools like the [Cloth Filter](../tools/cloth_filter.md)
and [Cloth Brush](../brushes/cloth.md)
work especially well when only simulating small areas at a time.
Face Sets can very easily be created with Expand to assign areas of action.

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/editing/expand.rst#L246).

Reference anchor: `face_set_expand_active`. ^rst-010db9187f1a2a79

## Expand Active Face Set

Section anchor. ^rst-3c07776f1c466fb7

**UI reference**
:Mode:      Sculpt Mode
:Menu:      **Face Sets → Expand Face Set by Topology**
:Shortcut:  **Shift-Alt-W**
Expands an existing face set with a geodesic falloff.
This operator uses the same internal operator as [bpy.ops.sculpt.expand](expand.md#^rst-f15e772ad955a391)
meaning all the hotkeys and functionality works the same as that tool.

**Note**
Using any of the Falloff shortcuts **1-4**
the operator to switch to [Expand Face Set by Topology](expand.md#^rst-9eab899ad7e6f437).

### Usage

Section anchor. ^rst-5a59b17d603d2cbc

**Resizing Face Sets**
Resize a Face Set along the surface distances.
It is an alternative to [Grow/Shrink Face Sets](face_sets.md#^rst-71e40b7d36871a4e)
which follows the topology instead of geodesic distances.

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/editing/expand.rst#L276).

**Joining Face Sets**
When holding **Ctrl** the expansion will instead snap to other Face Sets.
This is a fast way of joining multiple face sets into one.

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/editing/expand.rst#L282).

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/editing/expand.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/sculpt_paint/sculpting/editing/expand.html)
