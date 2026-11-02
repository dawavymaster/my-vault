---
title: "Curve"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/curves/editing/curve.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/curves/editing/curve.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/curves/editing/curve.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Curve

Section anchor. ^rst-0a3f4b8e33e4a513

This page covers the basics of curve editing.

Reference anchor: `modeling-curves-transform`. ^rst-0839325dbe5ed802

## Transform

Section anchor. ^rst-65f27c723074c3e1

**UI reference**
:Mode:      Edit Mode
:Menu:      **Curve → Transform**
A Bézier curve can be edited by transforming the locations of both control points and handles.
NURBS curve on the other hand has only control points.

**Move, Rotate, Scale**
Like other elements in Blender, curve control points and handles can be
moved, rotated, or scaled as described in
[Basic Transformations](../../../scene_layout/object/editing/transform/introduction.md).
**To Sphere, Shear, Bend, Push/Pull, Warp, Randomize**
The transform tools are described in
the [Transformations](../../meshes/editing/mesh/transform/index.md) sections.

Reference anchor: `modeling-curve-radius`. ^rst-b9156ac2b0b46a31

### Radius

Section anchor. ^rst-c96e991490342ce9

**UI reference**
:Mode:      Edit Mode
:Tool:      **Toolbar → Radius**
:Menu:      **Curve → Transform → Radius**
:Shortcut:  **Alt-S**
Controls the width of the extrusion along the "spinal" curve.
The radius will be interpolated from point to point (you can check it with the normals).
The *Radius* of the points is set using the *Radius* transform tool. Or in the Sidebar *Transform* panel.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_curves_editing_curve_extrude-radius.png).
> Figure option: :align: center
> Figure option: :width: 50%
One control point radius set to zero.

## Mirror

Section anchor. ^rst-f3e6711c79509d75

**UI reference**
:Mode:      Edit Mode
:Menu:      **Curve → Mirror**
:Shortcut:  **Ctrl-M**
The *Mirror* tool is also available, behaving exactly as with
[mesh vertices](../../meshes/editing/mesh/mirror.md).

## Snap

Section anchor. ^rst-72da96d1a26e0371

**UI reference**
:Mode:      Edit Mode
:Menu:      **Curve → Snap**
:Shortcut:  **Shift-S**
[Mesh snapping](../../../editors/3dview/controls/snapping.md) also works with curve components.
Both control points and their handles will be affected by snapping,
except for within itself (other components of the active curve).
Snapping works with 2D curves but points will be constrained to the local XY axes.

## Spin

Section anchor. ^rst-556da331307c48d0

**UI reference**
:Mode:      Edit Mode
:Menu:      **Curve → Spin**
The *Spin* operator only works for one dimensional [surface](../../surfaces/index.md) objects.
Its use for curves is currently not possible,
the full feature is documented in [Surface editing](../../surfaces/editing/surface.md#^rst-591c3627ca7325a7).

Reference anchor: `bpy.ops.curve.duplicate_move`. ^rst-cee8f084d3e2b8cc

## Add Duplicate

Section anchor. ^rst-40ad662bc86c9e6a

**UI reference**
:Mode:      Edit Mode
:Menu:      **Curve → Add Duplicate**
:Shortcut:  **Shift-D**
Duplicates the selected control points, along with the curve segments implicitly selected (if any).
If only a handle is selected, the full point will be duplicated too.
The copy is selected so you can move it to another place.

Reference anchor: `bpy.ops.curve.split`. ^rst-52ba55142760ab04

## Split

Section anchor. ^rst-55de9e71cb40e4c9

**UI reference**
:Mode:      Edit Mode
:Menu:      **Curve → Split**
:Shortcut:  **Y**
The *Split* operator separates the selected portion of a curve from the rest,
creating a new, independent curve segment.
This curve can then be moved or altered without affecting the other curve.

- If a segment of the curve is selected, it will be split off
as a new curve that can be moved or edited independently.
- If only a single control point is selected, it will be duplicated as a loose control point,
while the original remains attached to the rest of the curve.

Reference anchor: `bpy.ops.curve.separate`. ^rst-f7f8c33b5ce25566

## Separate

Section anchor. ^rst-b5ef2cf0de1b7f73

**UI reference**
:Mode:      Edit Mode
:Menu:      **Curve → Separate**
:Shortcut:  **P**
Separates curve objects that are made of multiple distinct curves into their own objects.

Note, if there is only one curve in a Curve object,
This operation will create a new Curve object with no control points.

Reference anchor: `bpy.ops.curve.cyclic_toggle`. ^rst-c30999d8b3b4122c

## Toggle Cyclic

Section anchor. ^rst-4cd55cd2c9912da4

**UI reference**
:Mode:      Edit Mode
:Menu:      **Curve → Toggle Cyclic**
:Shortcut:  **Alt-C**
Toggles between an open curve and closed curve (Cyclic).
Only curves with at least one selected control point will be closed/open.
The shape of the closing segment is based on the start and end handles for Bézier curves,
and as usual on adjacent control points for NURBS.
The only time a handle is adjusted after closing is if the handle is an *Auto* one.
Fig. [fig-curve-editing-open-close](curve.md#^rst-ddb6a7fcf9a12d55) is the same Bézier curve open and closed.

This action only works on the original starting control point or the last control point added.
Deleting a segment(s) does not change how the action applies;
it still operates only on the starting and last control points. This means that
**Alt-C** may actually join two curves instead of closing a single curve!
Remember that when a 2D curve is closed, it creates a renderable flat face.

Reference anchor: `fig-curve-editing-open-close`. ^rst-ddb6a7fcf9a12d55

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_curves_editing_curve_open-closed-cyclic.png).
Open and Closed curves.

Reference anchor: `bpy.ops.curve.spline_type_set`. ^rst-6e42813290af03e7

## Set Spline Type

Section anchor. ^rst-569cbe39fc577750

**UI reference**
:Mode:      Edit Mode
:Menu:      **Curve → Set Spline Type**
:Shortcut:  **V**
Converts splines in a curve object between Bézier, NURBS, Poly, and Catmull Rom types.
This is a basic conversion, meaning Blender does not preserve the exact shape or the number of control points.
For example, converting a NURBS spline to a Bézier spline maps each group of three NURBS control points
to a single Bézier control point with two handles.

**Type**
Specifies the target spline type. For more details on spline types, see the
[Spline Types](../structure.md#^rst-13d69baf4f369ac9) documentation.

**:Bézier:**
Converts the spline to a Bézier type.
    - Poly splines are converted with vector handles.
    - NURBS or Catmull Rom splines are converted with automatic handles.

**Note**
When converting a NURBS spline to Bézier, at least six points are required.
If the number of points is not a multiple of three, the spline will be truncated.

- :NURBS: Converts the spline to a NURBS type.
- :Poly: Converts the spline to a poly type.

**Handles**
Includes handle information during the conversion process.

Reference anchor: `bpy.ops.curve.reveal`. ^rst-64cd9dc7674ab1df

Reference anchor: `bpy.ops.curve.hide`. ^rst-dd59cafb0fb163c3

Reference anchor: `curves-show-hide`. ^rst-42b6b77bae2bf851

## Show/Hide

Section anchor. ^rst-acf422a277efc15e

**UI reference**
:Mode:      Edit Mode
:Menu:      **Curve → Show/Hide**
:Shortcut:  **Alt-H**, **H**, **Shift-H**
When in *Edit Mode*, you can hide and reveal elements from the display.
You can only show or hide control points, as segments are always shown,
unless all control points of the connected curve are hidden,
in which case the curve is fully hidden.

See [object-show-hide](../../../scene_layout/object/editing/show_hide.md#^rst-1aa410da36c7d372) in *Object Mode*.
See also the [Curve Display](../curve_display.md) panel.

## Clean Up

Section anchor. ^rst-031e13750ae6a27c

Reference anchor: `bpy.ops.curve.decimate`. ^rst-41824e7a15a9a45b

### Decimate Curve

Section anchor. ^rst-0551835334726e4c

**UI reference**
:Mode:      Edit Mode
:Menu:      **Curve → Clean Up → Decimate Curve**
The *Decimate Curve* operator reduces the number of control points
while trying to maintain the curves original shape.
This operator works similar to its [mesh counterpart](../../meshes/editing/mesh/cleanup.md#^rst-b1b340ea6492f921).

**Ratio**
The percentage of control points to remove.

**Note**
This tool can only decimate Bézier curves.

Reference anchor: `bpy.ops.curve.delete`. ^rst-02768aae673069e9

## Delete

Section anchor. ^rst-8f86f318453fc0b9

**UI reference**
:Mode:      Edit Mode
:Menu:      **Curve → Delete**
:Shortcut:  **X**, **Delete**
Options for the *Delete* pop-up menu:

**Vertices**
This will delete the selected control points, *without* breaking the curve
(i.e. the adjacent points will be directly linked, joined, once the intermediary ones are deleted).
Remember that NURBS order cannot be higher than its number of control points,
so it might decrease when you delete some control point.
Of course, when only one point remains, there is no more visible curve,
and when all points are deleted, the curve itself is deleted.
**Segment**
Deletes the segment that connects the selected control points and disconnecting them.

Reference anchor: `bpy.ops.curve.dissolve_verts`. ^rst-15f474cecb075b58

### Dissolve Vertices

Section anchor. ^rst-d5e4bfc8cf57161e

**UI reference**
:Mode:      Edit Mode
:Menu:      **Curve → Delete → Dissolve Vertices**
:Shortcut:  **Ctrl-X**
Deletes the selected control points, while the remaining segment
is fitted to the deleted curve by adjusting its handles.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_curves_editing_curve_make-segment.png).
Before deleting.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_curves_editing_curve_delete-vertices.png).
Deleting vertices.

**Row 2**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_curves_editing_curve_delete-segment.png).
Deleting segment.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_curves_editing_curve_dissolve-vertices.png).
Dissolve vertices.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/curves/editing/curve.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/curves/editing/curve.html)
