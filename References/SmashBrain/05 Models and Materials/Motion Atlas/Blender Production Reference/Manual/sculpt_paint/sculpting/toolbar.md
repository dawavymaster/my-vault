---
title: "Toolbar"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: sculpt_paint/sculpting/toolbar.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/toolbar.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/toolbar.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Toolbar

Section anchor. ^rst-6c29ac6840474876

The amount of tools in sculpt mode is very extensive.
This is an overview of all of them, categorized by their general functions.

## Sculpting Tools

Section anchor. ^rst-1f8c7d5f9d7223ef

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_sculpting_toolbar_brush.png).
> Figure option: :align: right
> Figure option: :width: 220
**[Brush](tools/brush_tool.md)**
Tool to use for any of the *Sculpt* mode brushes.

## Add Object Tools

Section anchor. ^rst-ad269ec05df75be7

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_sculpting_toolbar_primitives.png).
> Figure option: :align: right
General interactive tools to construct primitive geometry directly in Sculpt Mode.

**Warning**
It's worth noting these tools do not work when Dynatopo is enabled or
in the presence of an active Multires modifier.

**[Add Cube](../../editors/3dview/toolbar/add_cube.md#^rst-17d200fca63ba25e)**
Interactively add a cube mesh object.

**[Add Cone](../../editors/3dview/toolbar/add_cone.md#^rst-34b54f54ca468b7c)**
Interactively add a cone mesh object.
**[Add Cylinder](../../editors/3dview/toolbar/add_cylinder.md#^rst-670b7f00707d5aa9)**
Interactively add a cylinder mesh object.
**[Add Quad Sphere](../../editors/3dview/toolbar/add_quadsphere.md#^rst-3598de520f5fbe8f)**
Interactively add a quad sphere mesh object.
**[Add UV Sphere](../../editors/3dview/toolbar/add_uvsphere.md#^rst-159a0364405da9da)**
Interactively add a UV sphere mesh object.
**[Add Icosphere](../../editors/3dview/toolbar/add_icosphere.md#^rst-e34f9f33aa1be03c)**
Interactively add an icosphere mesh object.

## Gesture Tools

Section anchor. ^rst-1040bce894128115

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_sculpting_toolbar_gestures.png).
> Figure option: :align: right
General gesture tools to apply an operation via box, lasso, line and polyline shapes.
See [Gesture Tools](introduction/gesture_tools.md) for more information.

**[Mask Gesture Tools](tools/mask_tools.md)**
Create a mask via a gesture.

**[Hide Gesture Tools](tools/hide_tools.md)**
Hides/Shows geometry via a gesture.

**[Face Set Gesture Tools](tools/face_set_tools.md)**
Create a face set via a gesture.

**[Trim Gesture Tools](tools/trim_tools.md)**
Perform a Boolean operation via a gesture.

**[Line Project](tools/line_project.md)**
Flatten the geometry towards a drawn line.

## Filter Tools

Section anchor. ^rst-b2dc6236ec9fcb87

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_sculpting_toolbar_filters.png).
> Figure option: :align: right
Tools for applying effects on the entire unmasked and visible mesh.

**[Mesh Filter](tools/mesh_filter.md)**
Apply a deformation to all unmasked vertices.

**[Cloth Filter](tools/cloth_filter.md)**
Applies a cloth simulation to all unmasked vertices.

**[Color Filter](tools/color_filter.md)**
Changes the active color attribute on all unmasked vertices.

## Single Click Tools

Section anchor. ^rst-7e755ecf7a72c670

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_sculpting_toolbar_singleclick.png).
> Figure option: :align: right
Simpler tools that apply an operation on surfaces that are clicked on.

**[Edit Face Set](tools/edit_face_set.md)**
Modifies the face set under the cursor.

**[Mask by Color](tools/mask_by_color.md)**
Create a mask from any color from the color attribute by clicking on it.

## General Tools

Section anchor. ^rst-c651ee3ed0d62d1c

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_sculpting_toolbar_general.png).
> Figure option: :align: right
General transform and annotate tools like in other modes.

**[Move](tools/transforms.md)**
Translation tool.

**[Rotate](tools/transforms.md)**
Rotation tool.

**[Scale](tools/transforms.md)**
Scale tool.

**[Transform](tools/transforms.md)**
Adjust the objects translation, rotations and scale.

**[Annotate](../../interface/annotate_tool.md#^rst-2f717fd91341f86a)**
Draw free-hand annotation.

**[Annotate Line](../../interface/annotate_tool.md#^rst-bd3802186903537a)**
Draw straight line annotation.
**[Annotate Polygon](../../interface/annotate_tool.md#^rst-2dbbee2d5e1d7a01)**
Draw a polygon annotation.
**[Annotate Eraser](../../interface/annotate_tool.md#^rst-29a41536d62d255a)**
Erase previous drawn annotations.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/toolbar.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/sculpt_paint/sculpting/toolbar.html)
