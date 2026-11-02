---
title: "Toolbar"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/video_sequencer/preview/toolbar.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/video_sequencer/preview/toolbar.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/video_sequencer/preview/toolbar.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Toolbar

Section anchor. ^rst-6c29ac6840474876

**Selection tools**
**[Tweak](../../../interface/selecting.md#^rst-c4f89ae9f1d6befc)**
Select or move.
**[Select Box](../../../interface/selecting.md#^rst-f42d4cf6d347da01)**
Select images by dragging a box.
All images that intersect the box will be selected.
**[Select Circle](../../../interface/selecting.md#^rst-d9e1d5be3d69e6f7)**
Select images by dragging a circle. All images that intersect the path of
the circle will be selected.
**[Select Lasso](../../../interface/selecting.md#^rst-068bcebe14fcaa6f)**
Select images by drawing a lasso.

**Cursor**
Lets you move the [editors_sequencer_preview_2d-cursor](sidebar.md#^rst-d13980a2633b6a33) by clicking or dragging with **LMB**.

While dragging, you can press **X** or **Y** to constrain movement to an axis.

If you need extra precision, you can hold **Shift** to move the cursor more
slowly than the mouse, or type a number to move it by an exact amount.

The header shows how far the cursor has traveled, including the distance along each axis.

Instead of this tool, you can also drag the mouse while holding **Shift-RMB**
(works with all tools) or adjust the 2D Cursor Location in **Sidebar → View**.

**Note**
By default, the 2D Cursor is only shown while dragging it. To make it permanently
visible, enable the *2D Cursor* [overlay](display/overlays.md).

Reference anchor: `tool-sequencer-preview-move`. ^rst-9807be9dae2c52ca

**Move **G****
Lets you move the selected images by dragging with **LMB**.
Alternatively, you can press **G**, move the mouse, and finally click **LMB** to confirm
(or **RMB** to cancel).

If the [Active Tools](display/gizmos.md#^rst-f116d57a84fc0762)
gizmo is enabled, you can drag one of the colored arrows to only move along that one axis.
You can also press **X** or **Y** while moving: press once to constrain to the
corresponding global axis, a second time to constrain to the local axis,
and a third time to remove the constraint again. Yet another way is to hold
**MMB** and move the mouse horizontally or vertically.

If you need more precision, you can do one of the following while moving:

  - Hold **Shift** to move more slowly.
  - Type a number to move by an exact amount.
  - Use the arrow keys.

The header shows how far the image has moved, including the offset along each axis.

Instead of using this tool, you can also adjust the [Position](../../../video_editing/edit/montage/strips/strip_properties.md#^rst-d46331572dfc0f23)
in the Sidebar's *Strip* tab (only available in the *Sequencer* and *Sequencer & Preview* modes).

**Rotate **R****
Lets you rotate the selected images by holding **LMB** and moving the mouse in a circle.
Alternatively, you can press **R**, move the mouse, and finally click **LMB** to confirm
(or **RMB** to cancel).

Images are rotated around the [Pivot Point](controls/pivot_point.md#^rst-11ea87b871c13317),
so if it's off-center, the images will not just rotate but also move around it.

If you need more precision, you can do one of the following while rotating:

  - Hold **Shift** to rotate more slowly.
  - Hold **Ctrl** to rotate in increments of 5 degrees.
  - Type a number to rotate by an exact amount.
  - Use the arrow keys.

The header shows how much the image has rotated.

Instead of using this tool, you can also adjust the [Rotation](../../../video_editing/edit/montage/strips/strip_properties.md#^rst-b254019494c83d52)
in the Sidebar's *Strip* tab (only available in the *Sequencer* and *Sequencer & Preview* modes).

**Scale **S****
Lets you resize the selected images by dragging with **LMB**.
Alternatively, you can press **S**, move the mouse, and finally click **LMB** to confirm
(or **RMB** to cancel).

If the [Active Tools](display/gizmos.md#^rst-f116d57a84fc0762)
gizmo is enabled, you can drag one of the colored lines to only scale along that one axis.
You can also press **X** or **Y** while scaling: press once to constrain to the
corresponding global axis, a second time to constrain to the local axis,
and a third time to remove the constraint again. Yet another way is to hold
**MMB** and move the mouse horizontally or vertically.

Images are scaled around the [Pivot Point](controls/pivot_point.md#^rst-11ea87b871c13317),
so if it's off-center and you scale down, the images will not just become smaller
but also move towards it.

If you need more precision, you can do one of the following while scaling:

  - Hold **Shift** to scale more slowly.
  - Hold **Ctrl** to scale in increments of 10%.
  - Type a number to scale by an exact factor (e.g. `.5` to make it half the size).
  - Use the arrow keys.

The header shows the current scale factor.

Instead of using this tool, you can also adjust the [Scale](../../../video_editing/edit/montage/strips/strip_properties.md#^rst-f716458902e6993e)
in the Sidebar's *Strip* tab (only available in the *Sequencer* and *Sequencer & Preview* modes).

**Transform**
Lets you move, rotate, and scale images all using one tool.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_vse_preview_toolbar_transform.png).
The Transform tool

It works as follows:

  - Drag the cross in the center to move the image.
  - Drag the dot on the protruding line to rotate.
  - Drag one of the corners to scale equally along both axes.
  - Drag one of the sides to scale along just one axis.

**Sample**
Lets you sample a pixel's color by holding **LMB**. The editor will show the following information
about it on the bottom:

  - The X and Y coordinates, in pixels relative to the top left corner.
  - The red, green, blue, and alpha components of the pixel, as decimal values between 0 and 1.
  - The red, green, and blue components of the pixel with [Color Management](../../../render/color_management/index.md) applied.
  - The hue, saturation, value, and luminance components of the pixel with Color Management applied.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_vse_preview_sample-tool.png).
Sample tool example.

**[Annotate](../../../interface/annotate_tool.md#^rst-2f717fd91341f86a)**
Draw free-hand annotations.

**[Annotate Line](../../../interface/annotate_tool.md#^rst-bd3802186903537a)**
Draw a straight line annotation.
**[Annotate Polygon](../../../interface/annotate_tool.md#^rst-2dbbee2d5e1d7a01)**
Draw a polygon annotation.
**[Annotate Eraser](../../../interface/annotate_tool.md#^rst-29a41536d62d255a)**
Erase previously drawn annotations.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/video_sequencer/preview/toolbar.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/video_sequencer/preview/toolbar.html)
