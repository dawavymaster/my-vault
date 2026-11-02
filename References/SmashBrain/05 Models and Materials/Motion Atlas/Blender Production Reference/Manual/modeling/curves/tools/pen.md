---
title: "Curve Pen"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/curves/tools/pen.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/curves/tools/pen.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/curves/tools/pen.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.ops.curve.pen`. ^rst-1fff5765bf488f83

# Curve Pen

Section anchor. ^rst-6a9b407c46075471

**UI reference**
:Mode:      Edit Mode
:Tool:      **Toolbar → Curve Pen**
The Curve Pen tool allows you to construct and edit curves rapidly.

## Usage

Section anchor. ^rst-a0bb35a6ea71fdd7

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_curves_tools_pen_curve-properties.jpg).
> Figure option: :align: right
Curve Pen Preferences

The following preferences can be configured from:
**Preferences → Keymap → 3D View → Curve → 3D View Tool: Edit Curve, Curve Pen**.

**Extrude Point**
**LMB** click to add a new point connected to an existing point.

**Extrude Handle Type**
The [handle type](../structure.md#^rst-30ae0bc003289a6b) of the extruded points.
Can be either *Vector* or *Auto*.
However, the handle type switches to *Align* when handles are moved (See *Move Point*).

**Delete Point**
**Ctrl-LMB** click on an existing point to delete it.

**Insert Point**
**Ctrl-LMB** click on a [Curve Segment](../../../glossary/index.md#^rst-bc61be38e186230c) to insert a new control point between the two
adjacent control points. **Ctrl-LMB** click and drag to control the handles of the inserted points.

**Move Segment**
**LMB** drag on a segment in between two control points to adjust the handles, changing the shape of the
curve without affecting the location of any control points.

**Select Point**
**LMB** click to select a single point or handle at a time.

**Move point**
**LMB** drag to move existing points or handles. With an endpoint of a spline selected,
click and drag on empty space to *Extrude Point* and move the handle at the same time.

**Close Spline**
Make the spline [Cyclic](../../../glossary/index.md#^rst-f37cddd4ad70bbaf) by clicking the endpoints consecutively.

**Close Spline Method**
The condition for *Close Spline* to activate.

- :None: Turn off the Close Spline functionality.
**:On Press:**
Close the spline on mouse down. With this option, you may click and drag to adjust the handles of the endpoint.
**:On Click:**
Activate on mouse release. With this option, the *Close Spline* functionality will not be
triggered on click and drag.

**Toggle Vector**
Double **LMB** click on a handle to switch handle between *Vector* and *Auto* handle types.
Can be used to easily switch between sharp corners and smooth curves.

**Cycle Handle Type**
Double **LMB** click on the control point to cycle through all handle types.

## Hotkeys

Section anchor. ^rst-412c0f27031eafb2

**Free-Align Toggle**
Hold **LeftShift** while dragging a handle to switch between `Free` and `Align` handle types.
Can be used to create sharp corners along the curve.

**Move Adjacent Handle**
Hold **LeftCtrl** while dragging a handle to move the closer handle of the adjacent control point.
Can be helpful to make adjustments to newly created curve segments.

**Move Entire**
Hold **Spacebar** while dragging a handle to move the entire point.

**Link Handles**
Press **RightCtrl** while dragging a handle to mirror its movement on the opposite handle of the same point.

**Lock Handle Angle**
Hold **LeftAlt** while dragging a handle to limit the movement of the handle to its current direction,
so only its length can be adjusted.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/curves/tools/pen.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/curves/tools/pen.html)
