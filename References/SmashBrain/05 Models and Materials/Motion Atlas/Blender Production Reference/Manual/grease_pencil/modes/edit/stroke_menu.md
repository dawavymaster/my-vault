---
title: "Stroke Menu"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: grease_pencil/modes/edit/stroke_menu.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/edit/stroke_menu.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/edit/stroke_menu.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Stroke Menu

Section anchor. ^rst-c154b76132f50bd1

This page covers many of the tools in the *Strokes* menu.
These are tools that work primarily on strokes, however,
some also work with point selections.

Reference anchor: `bpy.ops.grease_pencil.stroke_subdivide`. ^rst-64fdaa60e0bd8e0c

## Subdivide

Section anchor. ^rst-d76cb89f700956a6

**UI reference**
:Mode:      Edit Mode
:Menu:      **Stroke → Subdivide**
The *Subdivide* operator adds new control points to selected curve segments by dividing them into smaller sections.
This is useful for creating smoother transitions, preparing curves for finer adjustments,
or adding more detail for animation or modeling.

**Number of Cuts**
Specifies the number of divisions for each selected segment; each cut adds one new control point per segment.
**Selected Points**
When enabled, limits the effect to only the selected points within the stroke.

Reference anchor: `bpy.ops.grease_pencil.stroke_subdivide_smooth`. ^rst-57c15ef17e7397a6

## Subdivide and Smooth

Section anchor. ^rst-fa37ee476bb52085

**UI reference**
:Mode:      Edit Mode
:Menu:      **Stroke → Subdivide and Smooth**
Subdivides and smooths the strokes by inserting points between the selected points.

**Number of Cuts**
The number of subdivisions to perform.
**Selected Points**
When enabled, limits the effect to only the selected points within the stroke.
**Iterations**
Number of times to repeat the procedure.
**Factor**
The amount of the smoothness on subdivided points.
**Smooth Endpoints**
Smooths the stroke's endpoints.
**Keep Shape**
Preserves the strokes shape.
**Position**
When enabled, the operator affect the points location.
**Radius**
When enabled, the operator affect the points thickness.
**Opacity**
When enabled, the operator affect the points strength (alpha).

Reference anchor: `bpy.ops.grease_pencil.stroke_simplify`. ^rst-863b869ffaa9fb55

## Simplify

Section anchor. ^rst-ee456bb4fb276c1e

**UI reference**
:Mode:      Edit Mode
:Menu:      **Stroke → Simplify**
Reduces the complexity of Grease Pencil strokes by strategically removing points.
This is useful for cleaning up strokes, optimizing performance,
and preparing drawings for further editing or animation.
There are multiple modes; described below:

### Fixed

Section anchor. ^rst-8ab4c36b8fd476c4

**UI reference**
:Mode:      Edit Mode
:Menu:      **Stroke → Simplify -- Fixed**
Deletes alternated points in the strokes, except the start and end points.

**Steps**
The number of times to repeat the procedure.

### Adaptive

Section anchor. ^rst-c2ce08ddb395f614

**UI reference**
:Mode:      Edit Mode
:Menu:      **Stroke → Simplify -- Adaptive**
Uses the RDP algorithm (Ramer-Douglas-Peucker algorithm) for points deletion.
The algorithm tries to obtain a similar line shape with fewer points.

**Factor**
Controls the amount of recursively simplifications applied by the algorithm.

### Sample

Section anchor. ^rst-aa4c2d642c10553b

**UI reference**
:Mode:      Edit Mode
:Menu:      **Stroke → Simplify -- Sample**
Recreates the stroke geometry with a predefined length between points.

**Length**
The distance between points on the recreated stroke.
Smaller values will require more points to recreate the stroke,
while larger values will result in fewer points needed to recreate the curve.

### Merge

Section anchor. ^rst-f3f8601d2af11a62

**UI reference**
:Mode:      Edit Mode
:Menu:      **Stroke → Simplify -- Merge**
Simplifies the stroke by merging points that are closer than the specified distance.

**Distance**
The maximum distance between vertices to determine which ones will be merged.

## Outline

Section anchor. ^rst-39827316779fba96

**UI reference**
:Mode:      Edit Mode
:Menu:      **Grease Pencil → Outline**
The *Outline* operator converts selected Grease Pencil strokes into closed perimeter shapes.
It creates new strokes around the outer boundary of the original stroke,
effectively generating a filled outline with adjustable thickness.

**View**
Defines the projection method used to generate the outline:

- :View: Use the current viewport perspective as the projection plane.
- :Front: Use the X-Z axes as the projection plane (front view).
- :Side: Use the Y-Z axes as the projection plane (side view).
- :Top: Use the X-Y axes as the projection plane (top view).
- :Camera: Use the active camera's perspective as the projection plane.
**Radius**
Sets the thickness of the outline on both sides of the original stroke.
Higher values result in a wider perimeter.
**Offset Factor**
Scales the stroke outline inward or outward.
  - Positive values push the perimeter outward.
  - Negative values pull it inward.
  - A value of 0 centers the perimeter on the original stroke.
**Corner Subdivisions**
Number of subdivisions used to smooth corners at stroke endpoints and joints.
Higher values result in smoother corners but increase stroke complexity.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modes_edit_stroke-menu_outline-1.png).
> Figure option: :width: 320px
Original stroke.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modes_edit_stroke-menu_outline-2.png).
> Figure option: :width: 320px
Stroke after applying the *Outline* operator.

Reference anchor: `bpy.ops.grease_pencil.stroke_trim`. ^rst-07efc8ae076d22c9

## Trim

Section anchor. ^rst-52546df25ecf9bf5

**UI reference**
:Mode:      Edit Mode
:Menu:      **Stroke → Trim**
Trims selected stroke to first loop or intersection.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modes_edit_stroke-menu_trim-1.png).
> Figure option: :width: 320px
Original stroke.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modes_edit_stroke-menu_trim-2.png).
> Figure option: :width: 320px
Result of trim operation.

## Join

Section anchor. ^rst-baccc7c5421517e9

Reference anchor: `bpy.ops.grease_pencil.join_selection`. ^rst-5444dfd2f035c26c

### Join

Section anchor. ^rst-05c27374788cecf4

**UI reference**
:Mode:      Edit Mode
:Menu:      **Stroke → Join → Join,**
Join two or more strokes into a single one.

**Type**
**:Join:**
**Ctrl-J**
Join selected strokes by connecting points.
**:Join and Copy:**
Join selected strokes by connecting points in a new stroke.
**Leave Gaps**
When enabled, do not use geometry to connect the strokes.

### Join and Copy

Section anchor. ^rst-5a824dd936fb0e08

**UI reference**
:Mode:      Edit Mode
:Menu:      **Stroke → Join → Join and Copy**
:Shortcut:  **Shift-Ctrl-J**
Same as [bpy.ops.grease_pencil.join_selection](stroke_menu.md#^rst-5444dfd2f035c26c) but *Type* defaults to *Join and Copy*.

Reference anchor: `bpy.ops.grease_pencil.move_to_layer`. ^rst-66cb94878570bb1e

## Move to Layer

Section anchor. ^rst-12167ddcfbab6430

**UI reference**
:Mode:      Edit Mode
:Menu:      **Stroke → Move to Layer**
:Shortcut:  **M**
Moves the selected strokes to a different layer.

A pop-up menu lists all layers and layer groups in the active Grease Pencil object.
Select a target to move the selected strokes.

**New Layer**
Creates a new layer and moves the selected strokes to it.

After selecting this option, a prompt appears to enter the name of the new layer.

Reference anchor: `bpy.ops.grease_pencil.stroke_material_set`. ^rst-4761a9e94d4b465b

## Assign Material

Section anchor. ^rst-7085f7472b7d2355

**UI reference**
:Mode:      Edit Mode
:Menu:      **Stroke → Assign Material**
Changes the material linked to the selected stroke.
You can choose the name of the material to be used by the selected stroke
from a list of materials of the current Grease Pencil object.

Reference anchor: `bpy.ops.grease_pencil.set_active_material`. ^rst-4530de9023e0b4b5

## Set as Active Material

Section anchor. ^rst-fdc90b8caeb721e6

**UI reference**
:Mode:      Edit Mode
:Menu:      **Stroke → Set as Active Material**
Sets the active object material based on the selected stroke material.

Reference anchor: `bpy.ops.grease_pencil.reorder`. ^rst-57712844e50b3dac

## Arrange

Section anchor. ^rst-3172de0632bfc5db

**UI reference**
:Mode:      Edit Mode
:Menu:      **Stroke → Arrange**
Change the drawing order of the strokes in the 2D layer.

**Bring to Front**
Moves to the top the selected points/strokes.
**Bring Forward**
Moves the selected points/strokes upper the next one in the drawing order.
**Send Backward**
Moves the selected points/strokes below the previous one in the drawing order.
**Send to Back**
Moves to the bottom the selected points/strokes.

Reference anchor: `bpy.ops.grease_pencil.cyclical_set`. ^rst-9cbcd82cb914ab0a

## Close

Section anchor. ^rst-b6ea3b007d7b61be

**UI reference**
:Mode:      Edit Mode
:Menu:      **Stroke → Close**
:Shortcut:  **F**
Close or open strokes by connecting the last and first point.

**Type**
- :Close All: Close all open selected strokes.
- :Open All: Open all closed selected strokes.
- :Toggle: Close or Open selected strokes as required.
**Match Point Density**
Add point in the new segment to keep the same density.

## Toggle Cyclic

Section anchor. ^rst-912bd69a6b2c4a3f

**UI reference**
:Mode:      Edit Mode
:Menu:      **Stroke → Toggle Cyclic**
Toggles between an open stroke and closed stroke (cyclic).

**Type**
- :Close All: Close all open selected strokes.
- :Open All: Open all closed selected strokes.
- :Toggle: Close or Open selected strokes as required.
**Match Point Density**
Add point in the new segment to keep the same density.

Reference anchor: `bpy.ops.grease_pencil.caps_set`. ^rst-b99c235e4f0e7dde

## Set Caps

Section anchor. ^rst-4b6ef67713c3eeea

**UI reference**
:Mode:      Edit Mode
:Menu:      **Stroke → Set Caps**
Toggle ending cap styles of the stroke.

**Rounded**
Sets stroke start and end points to rounded (default).

**Flat**
Toggle stroke start and end points caps to flat or rounded.

**Toggle Start**
Toggle stroke start point cap to flat or rounded.

**Toggle End**
Toggle stroke end point cap to flat or rounded.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modes_edit_stroke-menu_cap-1.png).
> Figure option: :width: 200px
Stroke ending with rounded caps.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modes_edit_stroke-menu_cap-2.png).
> Figure option: :width: 200px
Stroke ending with flat caps.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modes_edit_stroke-menu_cap-3.png).
> Figure option: :width: 200px
Stroke ending with combined caps.

Reference anchor: `bpy.ops.grease_pencil.stroke_switch_direction`. ^rst-f993c656dc4a9cb8

## Switch Direction

Section anchor. ^rst-f6765b79421f1984

**UI reference**
:Mode:      Edit Mode
:Menu:      **Stroke → Switch Direction**
The *Switch Direction* operator reverses the direction of the selected Grease Pencil stroke. This means the starting
point of the stroke becomes the endpoint, and vice versa. While this operation does not alter the visual appearance
of the stroke, but affects behaviors that rely on the point order, such as the
[Build Modifier](../../modifiers/generate/build.md).

Reference anchor: `bpy.ops.grease_pencil.set_start_point`. ^rst-48163ca80f613a5d

## Set Start Point

Section anchor. ^rst-9945a7a62bd7770f

**UI reference**
:Mode:      Edit Mode
:Menu:      **Stroke → Set Start Point**
Set the start point for cyclic strokes, determining the point where the stroke begins and ends when it loops.

Reference anchor: `bpy.ops.grease_pencil.set_uniform_thickness`. ^rst-0c000a3b27eda968

## Set Uniform Thickness

Section anchor. ^rst-7f8319461b8f1f73

**UI reference**
:Mode:      Edit Mode
:Menu:      **Stroke → Set Uniform Thickness**
Makes the thickness equal for the entire stroke.

**Thickness**
Thickness value to use on all points of the stroke.

Reference anchor: `bpy.ops.grease_pencil.set_uniform_opacity`. ^rst-398eb1bee3660d8c

## Set Uniform Opacity

Section anchor. ^rst-55bae4bff419fa99

**UI reference**
:Mode:      Edit Mode
:Menu:      **Stroke → Set Uniform Opacity**
Makes the opacity equal for the entire stroke.

**Opacity**
Opacity value to use on all points of the stroke.

Reference anchor: `bpy.types.GPencilSculptSettings.use_scale_thickness`. ^rst-411339e9e8a49556

## Scale Thickness

Section anchor. ^rst-54c694ca1d239df4

**UI reference**
:Mode:      Edit Mode
:Menu:      **Stroke → Scale Thickness**
When enabled, scales the stroke thickness during scale transformations.

Reference anchor: `bpy.ops.grease_pencil.set_curve_type`. ^rst-e5777ca079c360f0

## Set Curve Type

Section anchor. ^rst-c5b3a8630e890601

**UI reference**
:Mode:      Edit Mode
:Menu:      **Stroke → Set Curve Type**
:Shortcut:  **V**
Sets the spline type for the splines in the stroke component that are in the selection.

**Type**
Specifies the target spline type. For more details on spline types, see the
[Spline Types](../../../modeling/curves/structure.md#^rst-13d69baf4f369ac9) documentation.

**:Bézier:**
Converts the spline to a Bézier type.
    - Poly splines are converted with vector handles.
    - NURBS or Catmull Rom splines are converted with automatic handles.

**Note**
When converting a NURBS spline to Bézier, at least six points are required.
If the number of points is not a multiple of three, the spline will be truncated.

- :NURBS: Converts the spline to a NURBS type.
- :Poly: Converts the spline to a poly type.
- :Catmull Rom: Converts the spline to a Catmull Rom type.

**Handles**
Includes handle information during the conversion process.

Reference anchor: `bpy.ops.grease_pencil.set_curve_resolution`. ^rst-8fc1082e8668ffb2

## Set Resolution

Section anchor. ^rst-0232f448ac125198

**UI reference**
:Mode:      Edit Mode
:Menu:      **Stroke → Set Resolution**
Sets the number of points generated along each curve segment (between two handles).

Reference anchor: `bpy.ops.grease_pencil.set_stroke_type`. ^rst-e653e797c45e1333

## Set Stroke Type

Section anchor. ^rst-b548e1845df0fbab

**UI reference**
:Mode:      Edit Mode
:Menu:      **Stroke → Set Stroke Type**
Changes the type of the selected curves.

**Type**
**:Stroke:**
Converts the selected curves to stroke-only.
Any fill component is removed.
**:Fill:**
Converts the selected curves to fill-only.
The stroke outline is removed.
**:Both:**
Enables both stroke and fill components on the selected curves.

Reference anchor: `bpy.ops.grease_pencil.reset_uvs`. ^rst-b9523d855e42d6ec

## Reset UVs

Section anchor. ^rst-b380630b4b2e9438

**UI reference**
:Mode:      Edit Mode
:Menu:      **Stroke → Reset UVs**
Resets the UV transformation of the selected curves
to their default values.

This restores the stroke and fill UV mapping,
removing any scaling, rotation, or offset adjustments
applied to the material coordinates.

Reference anchor: `bpy.ops.grease_pencil.join_fills`. ^rst-1d463834d5ff4159

## Join Fills

Section anchor. ^rst-8376dce970db2428

**UI reference**
:Mode:      Edit Mode
:Menu:      **Stroke → Join Fills**
:Shortcut:  **Shift-J**
Merges multiple selected fill regions into a single fill.

This is useful when combining separate enclosed shapes
into one unified filled region.

Reference anchor: `bpy.ops.grease_pencil.separate_fills`. ^rst-78aa24f37d861e2d

## Separate Fills

Section anchor. ^rst-484c15dd0428b9f5

**UI reference**
:Mode:      Edit Mode
:Menu:      **Stroke → Separate Fills**
:Shortcut:  **Alt-P**
Splits a combined fill region into separate fills
based on their individual boundary curves.

This allows previously joined fill regions
to be edited independently again.

**Individual**
Create a separate fill for each individual stroke.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/edit/stroke_menu.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/grease_pencil/modes/edit/stroke_menu.html)
