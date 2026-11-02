---
title: "Precision"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: scene_layout/object/editing/transform/control/precision.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/editing/transform/control/precision.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/editing/transform/control/precision.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../../README.md) and [full license](../../../../../../LICENSE.txt).

# Precision

Section anchor. ^rst-13d904bc2a2f335c

**UI reference**
:Mode:      Object and Edit Modes
:Shortcut:  **Ctrl** and/or **Shift**
Holding **Ctrl** during a transform operation (such as move, rotate or scale)
will toggle [Transform Snapping](../../../../../editors/3dview/controls/snapping.md).
When using [Increment Snap](../../../../../editors/3dview/controls/snapping.md#^rst-ea926413c6eb1f8f)
this allows the transformation to be performed in discrete amounts.

Holding **Shift** during a transform operation will transform
the object at 1/10th the speed, allowing much finer control.

The magnitude of the transformation can be viewed in the 3D Viewport header.
Releasing **Ctrl** or **Shift** during the transformation will cause
the movement to revert back to its normal mode of operation.

**Note**
The snapping behaviors described on this page **only** apply
when [Increment Snap](../../../../../editors/3dview/controls/snapping.md#^rst-ea926413c6eb1f8f) is selected.

**Tip**
It is possible to enable both snapping and precision mode,
simply hold **Ctrl** and **Shift**. This has the following effects:

**Move**
Changes in 0.1 unit increments, regardless of zoom level.
**Rotation**
Changes in 1 unit increments.
**Scale**
Changes in 0.01 unit increments.

## Usage

Section anchor. ^rst-0029f5f7065520cb

### With Hotkeys

Section anchor. ^rst-5229e5abeaaa0c6c

Press **G**, **R** or **S** and then hold either **Ctrl**,
**Shift** or **Shift-Ctrl**.

### With the Transform Gizmo

Section anchor. ^rst-317c6f1da197c8ac

Select the gizmo handle then while moving the mouse hold **Ctrl**, **Shift** or **Shift-Ctrl**
to activate precision control or snapping.

**See also**
[Read more about the Transform Gizmo](../../../../../editors/3dview/display/gizmo.md).
**Tip: Combining with Other Controls**
All of the precision controls detailed on the page can be combined with
the [Axis Locking](axis_locking.md) controls and
used with the different [Pivot Points](../../../../../editors/3dview/controls/pivot_point/index.md).

## Snapping

Section anchor. ^rst-df2f8bbe02d582f9

### Move

Section anchor. ^rst-d4efbd7dbb6e4da1

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/scene-layout_object_editing_transform_control_precision_units.png).
> Figure option: :align: right
> Figure option: :width: 200px
> Figure option: :figwidth: 200px
One unit (default zoom level).

Snapping while moving objects changes the object location in 1 unit increments.
While in an [aligned view](../../../../../editors/3dview/navigate/align.md),
The increment amount is changed based on the [zoom level](../../../../../editors/3dview/navigate/navigation.md#^rst-f0a292c24a549f2b).
For example, at a base zoom level objects are moved in increments of 1 unit (i.e. between the two light gray lines).
Zooming in enough to see the next set of gray lines will snap in increments of 1/10 of a unit.
Zooming in further until will snap in increments of 1/100 of a unit and so on until the zoom limit is reached.
Zooming out will have the opposite effect and
cause movement to happen by increments of 10, 100 units, etc.

> Source layout/condition: `container lead`. Content below is preserved without Sphinx layout/conditional evaluation.
> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/editing/transform/control/precision.rst#L92).

### Rotation

Section anchor. ^rst-255d40102b6326e0

Holding **Ctrl** will cause rotations of 5 degrees.

### Scale

Section anchor. ^rst-ede2ced01c8531ac

Holding **Ctrl** will cause size changes in increments of 0.1 units.

**Note: Snapping Modes**
Note that when you are [Snapping To](../../../../../editors/3dview/controls/snapping.md#^rst-ea926413c6eb1f8f)
something other than *Increment*,
holding **Ctrl** will cause the selection to snap to that nearest element.

Read more about [snapping](../../../../../editors/3dview/controls/snapping.md).

## Precision

Section anchor. ^rst-7a0cee2de77e3edd

Holding **Shift** during transformations allows for very fine control that does not
rely on fixed increments. Rather, large movements of the mouse across
the screen only result in small transformations of the selection.

In rotation mode the selected element will be rotate in 0.01 degree increments.

---

[Reference library index](../../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/editing/transform/control/precision.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/scene_layout/object/editing/transform/control/precision.html)
