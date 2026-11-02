---
title: "Curves"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/curves_new/editing/curves.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/curves_new/editing/curves.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/curves_new/editing/curves.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Curves

Section anchor. ^rst-b2059a543cf27d1a

## Transform

Section anchor. ^rst-7a81dcd47494668d

**UI reference**
:Mode:      Edit Mode
:Menu:      **Curves → Transform**
A curves object can be edited by transforming the locations of control points.

**Move, Rotate, Scale**
Like other elements in Blender, control points can be moved, rotated, or scaled as described in
[Basic Transformations](../../../scene_layout/object/editing/transform/introduction.md).
**To Sphere, Shear, Bend, Push/Pull**
The transform tools are described in
the [Transformations](../../meshes/editing/mesh/transform/index.md) sections.

Reference anchor: `modeling-curves-radius`. ^rst-fd6d8e35b0685ddd

### Radius

Section anchor. ^rst-cb3e688910d6d037

**UI reference**
:Mode:      Edit Mode
:Tool:      **Toolbar → Radius**
:Menu:      **Curves → Transform → Radius**
:Shortcut:  **Alt-S**
The Radius allows you to directly control the width of the extrusion along the "spinal" curve.
The radius will be interpolated from point to point (you can check it with the normals).
The *Radius* of the points is set using the *Radius* transform tool. Or in the Sidebar *Transform* panel.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_curves_editing_curve_extrude-radius.png).
> Figure option: :align: center
> Figure option: :width: 50%
One control point radius set to zero.

## Mirror

Section anchor. ^rst-05ad45580e4a79cb

**UI reference**
:Mode:      Edit Mode
:Menu:      **Curves → Mirror**
:Shortcut:  **Ctrl-M**
The *Mirror* tool is also available, behaving exactly as with
[mesh vertices](../../meshes/editing/mesh/mirror.md).

## Snap

Section anchor. ^rst-2f3e2d44ada1e796

**UI reference**
:Mode:      Edit Mode
:Menu:      **Curves → Snap**
:Shortcut:  **Shift-S**
[Mesh snapping](../../../editors/3dview/controls/snapping.md) also works with curve components.
Both control points and their handles will be affected by snapping,
except for within itself (other components of the active curve).
Snapping works with 2D curves but points will be constrained to the local XY axes.

Reference anchor: `bpy.ops.curves.duplicate_move`. ^rst-09dab5158215119b

## Duplicate

Section anchor. ^rst-f6660625fb9bfa19

**UI reference**
:Mode:      Edit Mode
:Menu:      **Curves → Duplicate**
:Shortcut:  **Shift-D**
This operator duplicates the selected control points,
along with the curve segments implicitly selected (if any).
> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/curves_new/editing/curves.rst#L88).

The copy is selected so you can move it to another place.

Reference anchor: `bpy.ops.curves.extrude_move`. ^rst-8818fe835af72c8e

## Extrude Curve and Move

Section anchor. ^rst-60178de686918689

**UI reference**
:Mode:      Edit Mode
:Menu:      **Curves → Extrude Curve and Move**
:Shortcut:  **E**
Extrudes points by duplicating the selected points, which then can be moved,
and connecting those points back to the original curve creating a continuous curve.

Reference anchor: `bpy.ops.curves.attribute_set`. ^rst-619369924f2698e3

## Set Attribute

Section anchor. ^rst-c6d0197ab78ee816

**UI reference**
:Mode:      Edit Mode
:Menu:      **Curves → Set Attribute**
Opens a pop-up window showing the name of the [Active](../../../glossary/index.md#^rst-ba5d4c21c3e5957a) [Attribute](../../../glossary/index.md#^rst-9f92166dd94831d6)
as well as the value of that attribute for the selected points
From there, you assign a new value to a selected attribute across all selected points.

This operator is useful for uniformly setting attribute values.

Reference anchor: `bpy.ops.curves.curve_type_set`. ^rst-455ad4e87a2d64e9

## Set Curve Type

Section anchor. ^rst-b17c01ec759f66ca

**UI reference**
:Mode:      Edit Mode
:Menu:      **Curves → Set Curve Type**
:Shortcut:  **V**
Converts splines in a curve object between Bézier, NURBS, Poly, and Catmull Rom types.
This is a basic conversion, meaning Blender does not preserve the exact shape or the number of control points.
For example, converting a NURBS spline to a Bézier spline maps each group of three NURBS control points
to a single Bézier control point with two handles.

**Type**
Specifies the target spline type. For more details on spline types, see the
[Spline Types](../../curves/structure.md#^rst-13d69baf4f369ac9) documentation.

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

## Toggle Cyclic

Section anchor. ^rst-52e32b2f8d7054e2

**UI reference**
:Mode:      Edit Mode
:Menu:      **Curves → Toggle Cyclic**
:Shortcut:  **Alt-C**
Toggles between an open curve and closed curve (Cyclic).
Only curves with at least one selected control point will be closed/open.
The shape of the closing segment is based on the start and end handles for Bézier curves,
and as usual on adjacent control points for NURBS.
The only time a handle is adjusted after closing is if the handle is an *Auto* one.
Fig. [fig-curves-editing-open-close](curves.md#^rst-a4fefb3b321a5951) is the same Bézier curve open and closed.

This action only works on the original starting control point or the last control point added.
Deleting a segment(s) does not change how the action applies;
it still operates only on the starting and last control points. This means that
**Alt-C** may actually join two curves instead of closing a single curve!
Remember that when a 2D curve is closed, it creates a renderable flat face.

Reference anchor: `fig-curves-editing-open-close`. ^rst-a4fefb3b321a5951

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_curves_editing_curve_open-closed-cyclic.png).
Open and Closed curves.

Reference anchor: `bpy.ops.curves.separate`. ^rst-212c0de72664a9d7

## Separate

Section anchor. ^rst-2567a634cb5bd048

**UI reference**
:Mode:      Edit Mode
:Menu:      **Curves → Separate**
:Shortcut:  **P**
Separates the selected curve geometry into their own curve object.

Reference anchor: `bpy.ops.curves.delete`. ^rst-b82799be07bad53b

## Delete

Section anchor. ^rst-c1818a6b9d715f78

**UI reference**
:Mode:      Edit Mode
:Menu:      **Curves → Delete**
:Shortcut:  **X**
The Delete operator can remove Control Points or Segments.
Deleting can be used to make curves shorter or simplify
segments by deleting control points in the mid section of a segment.

Reference anchor: `bpy.ops.curves.split`. ^rst-6a6165a166f2041f

## Split

Section anchor. ^rst-2ff0f310ee820201

**UI reference**
:Mode:      Edit Mode
:Shortcut:  **Y**
The *Split* operator separates the selected portion of a curve from the rest,
creating a new, independent curve segment.
This curve can then be moved or altered without affecting the other curve.

- If a segment of the curve is selected, it will be split off
as a new curve that can be moved or edited independently.
- If only a single control point is selected, it will be duplicated as a loose control point,
while the original remains attached to the rest of the curve.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/curves_new/editing/curves.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/curves_new/editing/curves.html)
