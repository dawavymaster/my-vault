---
title: "Mask"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: sculpt_paint/sculpting/editing/mask.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/editing/mask.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/editing/mask.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `sculpt-mask-menu`. ^rst-5bb4aa651638113b

Reference anchor: `bpy.ops.paint.mask`. ^rst-c449d3f03c543d2f

# Mask

Section anchor. ^rst-4cc2b1cee1ab43ae

This page details the mask related shortcut operators and menu operators in sculpt mode.
Other related information to masks can also be found at the bottom of the page.

**UI reference**
:Mode:      Sculpt Mode
:Menu:      **Mask**
:Shortcut:  **A**
Masks can be edited across all visible faces.
Using **A** opens a pie menu to choose the most common operations.

Reference anchor: `mask_invert`. ^rst-a097af5d2ad70313

## Invert Mask

Section anchor. ^rst-5e6aa866ab4e9838

**UI reference**
:Mode:      Sculpt Mode
:Menu:      **Mask → Invert Mask**
:Shortcut:  **A**, **Ctrl-I**
Inverts the visible mask.
This is often useful when the masked vertices are the surfaces you want to sculpt/paint.
In that case create a mask and then invert it.

Reference anchor: `bpy.ops.paint.mask_flood_fill`. ^rst-b980235fc50d0f39

## Fill Mask

Section anchor. ^rst-93b72541e82611d5

**UI reference**
:Mode:      Sculpt Mode
:Menu:      **Mask → Fill Mask**
Fully masks the visible geometry.
Alternatively it is common to clear and then invert a mask via **A**
to achieve the same effect.

Reference anchor: `mask_clear`. ^rst-2225b55bf828ce3d

## Clear Mask

Section anchor. ^rst-d41a0e66486f2981

**UI reference**
:Mode:      Sculpt Mode
:Menu:      **Mask → Clear Mask**
:Shortcut:  **A**, **Alt-M**
Removes the mask on all visible vertices.
To completely remove the mask data, see [Clear Sculpt-Mask Data](mask.md#^rst-d3dab2c5bf8702a7).

Reference anchor: `bpy.ops.paint.mask_box_gesture`. ^rst-b12a29c4d164c080

## Box Mask

Section anchor. ^rst-d36c4efae9487639

**UI reference**
:Mode:      Sculpt Mode
:Menu:      **Mask → Box Mask**
:Shortcut:  **B**
Works like the [Box Mask](../tools/mask_tools.md#^rst-0aed35ecd5dd6313) tool, it creates a rectangular mask region.
Hold **Shift** or press **MMB** to clear the mask of the selected region.

Reference anchor: `bpy.ops.paint.mask_lasso_gesture`. ^rst-a8ea30673bf54219

## Lasso Mask

Section anchor. ^rst-b13172369bc13ca9

**UI reference**
:Mode:      Sculpt Mode
:Menu:      **Mask → Lasso Mask**
:Shortcut:  **Ctrl-RMB**
Can be used to create a free-form mask, similar to the [Lasso Mask](../tools/mask_tools.md#^rst-742172c6fbb55c4f) tool.
This is very commonly used.

**Tip**
To clear the mask of areas with the *Lasso Mask*, first invert the mask,
use *Lasso Mask*, and then invert the mask back.

Reference anchor: `bpy.ops.sculpt.mask_filter`. ^rst-d2590c17014c33dc

## Mask Filters

Section anchor. ^rst-29264ba6b16f3bfd

**UI reference**
:Mode:      Sculpt Mode
:Menu:      **Mask → Smooth/Sharpen Mask, Grow/Shrink Mask, Increase/Decrease Contrast**
:Shortcut:  **A**
Similarly to other [Filter Tools](../introduction/filters.md),
mask filters are operations that are applied to the whole mask.

**Type**
**Smooth/Sharpen Mask**
Changes the sharpness of the mask edge.
Using this can be faster and more consistent than smoothing the mask
with the [Mask](../brushes/mask.md) brush.
**Grow/Shrink Mask**
Further grow or shrink the mask along the surface of the mesh.
**Increase/Decrease Contrast**
Changes the contrast of the mask.

In the [Adjust Last Operation](../../../interface/undo_redo.md#^rst-aef268894086f8e8) panel there are further options
to add iterations for a stronger effect.

**Iterations**
The number of times the filter is applied.

**Auto Iteration Count**
Use an automatic number of iterations based on the number of vertices of the sculpt.
Disable this option to set the Iterations manually.

**Tip**
An alternative to Iterations is to use [Repeat Last](../../../interface/undo_redo.md#^rst-fa16a6709d618444)
via the shortcut **Shift-R**.

## Expand Mask

Section anchor. ^rst-4bc739430c62d93f

**Note**
More info on Mask Expand along Topology at the [Expand page](expand.md#^rst-f15e772ad955a391).

Reference anchor: `bpy.ops.sculpt.paint_mask_extract`. ^rst-92449e404db2678b

## Mask Extract

Section anchor. ^rst-6e02d536080a902e

**UI reference**
:Mode:      Sculpt Mode
:Menu:      **Mask → Mask Extract**
Creates a duplicate mesh object based on masked geometry.
The extracted geometry is also further processed by default for a cleaner result.

**Threshold**
Minimum mask value to consider the vertex valid to extract a face from the original mesh.

**Add Boundary Loop**
Creates and extra boundary loop on the edges of the geometry,
making it easier smooth the boundaries and apply additional modifiers.

**Smooth Iterations**
Smooth iterations applied to the extracted mesh.

**Project to Sculpt**
Project the extracted mesh on to the original sculpt object.

**Extract as Solid**
Adds a [Solidify Modifier](../../../modeling/modifiers/generate/solidify.md) to the newly created mesh object.

Reference anchor: `bpy.ops.sculpt.paint_mask_slice`. ^rst-6ee06b92a6ee4dc8

## Mask Slice

Section anchor. ^rst-f0ac34129072bc9d

**UI reference**
:Mode:      Sculpt Mode
:Menu:      **Mask → Mask Slice**
Removes the masked vertices from the mesh.

**Threshold**
Minimum mask value to consider the vertex valid to extract a face from the original mesh.

**Fill Holes**
Fills concave holes with geometry that might have resulted from the *Mask Slice* operation.

**Tip**
If nothing is masked, this operation can be used to just fill all holes.
Especially when using [Trim Tools](../tools/trim_tools.md)
tools and the [Voxel Remesher](../tool_settings/remesh.md)

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/editing/mask.rst#L202).

**Slice to New Object**
Create a new object from the masked geometry.

Reference anchor: `bpy.ops.sculpt.mask_from_cavity`. ^rst-2c6b0e1a46535e5a

## Mask From Cavity

Section anchor. ^rst-9681119230fca41e

**UI reference**
:Mode:      Sculpt Mode
:Menu:      **Mask → Mask from Cavity**
Generates a mask based on the cavity of the surface. The settings of the operation can be changed
in the [Adjust Last Operation](../../../interface/undo_redo.md) panel.

**Mode**
Choose how the newly created mask is mixed with the existing one. By default it will replace the old mask via
"Mix".
**Mix Factor**
The factor of the mix effect. Choose how strong the new mask is applied on the existing one.
**Automask Settings**
The same settings as the [Auto-Masking](../controls.md) settings are applied.
**Factor**
Same as [Auto-Masking](../controls.md).
**Blur**
Same as [Auto-Masking](../controls.md).
**Invert**
Same as [Auto-Masking](../controls.md).
**Custom Curve**
Same as [Auto-Masking](../controls.md).

Reference anchor: `sculpt-mask_from_mesh_boundary`. ^rst-20d1944d646d658c

## Mask From Mesh Boundary

Section anchor. ^rst-5c9387fa09dcf111

**UI reference**
:Mode:      Sculpt Mode
:Menu:      **Mask → Mask from Mesh Boundary**
Generates a mask based on the topological islands of the mesh. The settings of the operation can be changed
in the [Adjust Last Operation](../../../interface/undo_redo.md) panel.

**Mode**
Choose how the newly created mask is mixed with the existing one. By default it will replace the old mask via
"Mix".
**Mix Factor**
The factor of the mix effect. Choose how strong the new mask is applied on the existing one.
**Automask Settings**
The same settings as the [Auto-Masking](../controls.md) settings are applied.
**Propagation Steps**
Same as [Auto-Masking](../controls.md).

Reference anchor: `bpy.ops.sculpt.mask_from_boundary`. ^rst-ce98ece933e1f1d3

## Mask From Face Sets Boundary

Section anchor. ^rst-6efcc16ad99fcb23

**UI reference**
:Mode:      Sculpt Mode
:Menu:      **Mask → Mask from Face Sets Boundary**
Generates a mask based on the face set islands of the mesh. The settings of the operation can be changed
in the [Adjust Last Operation](../../../interface/undo_redo.md) panel.

**Mode**
Choose how the newly created mask is mixed with the existing one. By default it will replace the old mask via
"Mix".
**Mix Factor**
The factor of the mix effect. Choose how strong the new mask is applied on the existing one.
**Automask Settings**
The same settings as the [Auto-Masking](../controls.md) settings are applied.
**Propagation Steps**
Same as [Auto-Masking](../controls.md).

Reference anchor: `bpy.ops.sculpt.mask_by_color`. ^rst-3f50174287220f10

## Mask by Color

Section anchor. ^rst-fd6a0c2c3765a79a

**UI reference**
:Mode:      Sculpt Mode
:Menu:      **Mask → Mask by Color**
Click on any color on the mesh to create a new mask (based on the active color attribute).

**Threshold**
How much changes in color affect the mask generation. A smaller threshold includes fewer similar colors.
A larger threshold includes much more similar colors.
**Contiguous**
Mask only contiguous color areas. Colors that don't touch the one that you click on will not be masked.
**Invert**
Invert the generated mask.
**Preserve Previous Mask**
Preserve previous mask and add or subtract the new one generated by the colors.

**See also**
[Mask by Color Tool](../tools/mask_by_color.md)
Reference anchor: `bpy.ops.sculpt.mask_init`. ^rst-dea3c249a22692b2

## Random Mask

Section anchor. ^rst-cabdce060beb239a

**UI reference**
:Mode:      Sculpt Mode
:Menu:      **Mask → Random Mask**
Generates a mask with random values for the entire object based on different mesh data.

**Per Vertex**
Assigns a random mask value for each vertex.
**Per Face Set**
Assigns a random mask value for each [Face Set](face_sets.md).
**Per Loose Mask**
Assigns a random mask value for each disjoint part of the mesh.

Reference anchor: `Mask Display Settings`. ^rst-02a2f3055411495c

## Display Settings

Section anchor. ^rst-ed9e2e0fa57815ce

**UI reference**
:Mode:      Sculpt Mode
:Popover:   **Viewport Overlays -- Sculpt → Mask**
The mask display can be toggled as a [viewport overlay](../../../editors/3dview/display/overlays.md).
In the overlay popover, the opacity of the mask overlay can be adjusted to make it more or less visible on the mesh.

Reference anchor: `sculpt_mask_clear-data`. ^rst-94ad1c9fb3527952

## Clear Sculpt-Mask Data

Section anchor. ^rst-d3dab2c5bf8702a7

**UI reference**
:Mode:      Object/Edit Mode
:Menu:      **Properties → Object Data → Geometry Data → Clear Sculpt-Mask Data**
Completely frees the mask data layer from the mesh. While not a huge benefit,
this can speed-up sculpting if the mask is no longer being used.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/editing/mask.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/sculpt_paint/sculpting/editing/mask.html)
