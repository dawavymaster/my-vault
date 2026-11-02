---
title: "Control Points"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/curves/editing/control_points.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/curves/editing/control_points.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/curves/editing/control_points.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Control Points

Section anchor. ^rst-05616003116652fe

Reference anchor: `bpy.ops.curve.extrude_move`. ^rst-0872efe1af4d8c45

Reference anchor: `modeling-curves-extrude`. ^rst-d36b5a668b95c93c

## Extrude Curve and Move

Section anchor. ^rst-e22d9cdc53954d0c

**UI reference**
:Mode:      Edit Mode
:Menu:      **Control Points → Extrude Curve and Move**
:Shortcut:  **E**
Extrudes points by duplicating the selected points, which then can be moved,
and connecting those points back to the original curve creating a continuous curve.

Reference anchor: `bpy.ops.curve.make_segment`. ^rst-b23b91cff7845c1f

Reference anchor: `modeling-curves-make-segment`. ^rst-9612cc118d6fbc0a

## Make Segment

Section anchor. ^rst-a589f1fe66e45b06

**UI reference**
:Mode:      Edit Mode
:Menu:      **Control Points → Make Segment**
:Shortcut:  **F**
Connects two disconnected control points.
The selection must be loose points, or the first/last point of a curve, then press **F**.
If the points belong to different curves, these are joined by a segment to become a single curve.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_curves_editing_control-points_two-curves.png).
Two curves before.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_curves_editing_curve_make-segment.png).
Curve after joining.

Note that you can only join curves of the same type (i.e. Bézier with Bézier, NURBS with NURBS).
Additionally, you can close a curve by toggling cyclic.

Reference anchor: `bpy.ops.transform.tilt`. ^rst-d72aaa5ac8c59625

Reference anchor: `modeling-curve-tilt`. ^rst-f594509315f9bd02

## Tilt

Section anchor. ^rst-133bab912dff32e5

**UI reference**
:Mode:      Edit Mode
:Tool:      **Toolbar → Tilt**
:Menu:      **Control Points → Tilt**
:Shortcut:  **Ctrl-T**
This setting controls how the normals (visualized as arrows)
twist around each control point -- so it is only relevant with 3D curves!
The tilt will be interpolated from point to point (you can check it with the normals).

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_curves_editing_control-points_extrude-mean-tilt.png).
> Figure option: :align: center
> Figure option: :width: 50%
30 degree Mean Tilt of all control points.

Reference anchor: `bpy.ops.curve.tilt_clear`. ^rst-585a515c6d6dc0b6

## Clear Tilt

Section anchor. ^rst-5b1fc9447eb5a3e2

**UI reference**
:Mode:      Edit Mode
:Menu:      **Control Points → Clear Tilt**
:Shortcut:  **Alt-T**
You can also reset the tilt to its default value (i.e. perpendicular to the original curve plane).
With NURBS, the tilt is always smoothly interpolated. However, with Bézier,
you can choose the [interpolation algorithm](../properties/active_spline.md#^rst-0a1e98418c0920e5).

Reference anchor: `bpy.ops.curve.handle_type_set`. ^rst-1621f67832a46ef1

## Set Handle Type

Section anchor. ^rst-0c0cf33982bab12c

**UI reference**
:Mode:      Edit Mode
:Menu:      **Control Points → Set Handle Type**
:Shortcut:  **V**
Handle types are a property of [Bézier curves](../structure.md#^rst-6955c452cce8f305) and
can be used to alter features of the curve.
For example, switching to *Vector handles* can be used to create curves with sharp corners.
Read the [Bézier curves](../structure.md#^rst-30ae0bc003289a6b) page for more details.

**Toggle Free/Align**
Additionally, this operator can be used to toggle between Free and Aligned handle types.

Reference anchor: `bpy.ops.curve.normals_make_consistent`. ^rst-e8bee6af0229a6c7

## Recalculate Handles

Section anchor. ^rst-6c5cf31d097fe269

**UI reference**
:Mode:      Edit Mode
:Menu:      **Control Points → Recalculate Handles**
:Shortcut:  **Shift-N**
The *Recalculate Handles* operator rotates the selected control point's handle to be tangential to the curve.
This can be used to make curves smoother and more consistent looking.

**Length**
Recalculates the length of the handles so they are all the same length.

Reference anchor: `bpy.ops.curve.smooth`. ^rst-2d3da949bf883dfa

## Smooth

Section anchor. ^rst-c824f76852efa06d

**UI reference**
:Mode:      Edit Mode
:Menu:      **Control Points → Smooth**
For Bézier curves, this smoothing operation reduces the distance between
the selected control point(s) and their neighbors,
while keeping the neighbors anchored. Does not effect control point tangents.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_curves_editing_control-points_smoothing-1.png).
Original, unsmoothed Curve.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_curves_editing_control-points_smoothing-2.png).
Entire curve smoothed over 20 times by holding **Shift-R** to repeat last step.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_curves_editing_control-points_smoothing-3.png).
Only three control points in the center smoothed over 20 times.

Reference anchor: `bpy.ops.curve.smooth_tilt`. ^rst-3c69473c172f9898

## Smooth Curve Tilt

Section anchor. ^rst-d95278630b63decb

**UI reference**
:Mode:      Edit Mode
:Menu:      **Control Points → Smooth Curve Tilt**
The *Smooth Curve Tilt* operator interpolates the *Tilt* value for the selected control points.
This will reduce sharp changes in the curve's *Tilt* and give a smooth transition between points.

Reference anchor: `bpy.ops.curve.smooth_radius`. ^rst-08e7c6bfb03b0132

## Smooth Curve Radius

Section anchor. ^rst-e975e9368ebfca68

**UI reference**
:Mode:      Edit Mode
:Menu:      **Control Points → Smooth Curve Radius**
The *Smooth Curve Radius* operator interpolates the *Radius* value for the selected control points.
This will reduce sharp changes in the curve's *Radius* and give a smooth transition between points.

Reference anchor: `bpy.ops.curve.smooth_weight`. ^rst-81601b5491ec4333

## Smooth Curve Weight

Section anchor. ^rst-a735a00f9ec91b57

**UI reference**
:Mode:      Edit Mode
:Menu:      **Control Points → Smooth Curve Weight**
The *Smooth Curve Weight* operator interpolates the *Weight* value for the selected control points.
This will reduce sharp changes in the curve's *Weight* and give a smooth transition between points.

## Hooks

Section anchor. ^rst-691a1df68cd0f22c

**UI reference**
:Mode:      Edit Mode
:Menu:      **Control Points → Hooks**
:Shortcut:  **Ctrl-H**
[Hooks](../../modifiers/deform/hooks.md) can be added to control one or more points with other objects.

## Make Vertex Parent

Section anchor. ^rst-d8282ab87d950f40

**UI reference**
:Mode:      Edit Mode
:Menu:      **Control Points → Make Vertex Parent**
:Shortcut:  **Ctrl-P**
You can make other selected objects [children](../../../scene_layout/object/editing/parent.md#^rst-1c5c42f0f0c1ff0a)
of one or three control points, as with mesh objects.

To select a mesh (that is in view) while editing a curve, **Ctrl-P** click on it.
Select either one or three control points,
then **Ctrl-LMB** the object and use **Ctrl-P** to make a vertex parent.
Selecting three control points will make the child follow
the median point between the three vertices. An alternative would be to use
a [Child Of constraint](../../../animation/constraints/relationship/child_of.md).
See also the [Curve modifier](../../modifiers/deform/curve.md).

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/curves/editing/control_points.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/curves/editing/control_points.html)
