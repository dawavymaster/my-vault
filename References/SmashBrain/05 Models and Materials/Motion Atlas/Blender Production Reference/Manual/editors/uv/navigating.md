---
title: "Navigating"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/uv/navigating.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/uv/navigating.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/uv/navigating.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Navigating

Section anchor. ^rst-30254eb63e3699c9

## 2D Viewport

Section anchor. ^rst-e62e21eb5766d40b

Panning can be done by dragging with **MMB**.

Zooming can be done using **Wheel** or **NumpadPlus**/**NumpadMinus**.

Reference anchor: `editors-uv-navigate-gizmos`. ^rst-fb7a8c198abe1035

## Gizmos

Section anchor. ^rst-c60970f26097e5a4

At the top of the UV Editor, next to the Sidebar region, navigation gizmos are available.
These provide on-screen controls for panning and zooming the view, which can be useful when
a mouse wheel is not available or when working on touch-based or pen-based devices.

The pan gizmo allows dragging the view in any direction, while the zoom gizmo adjusts the
view scale interactively.

When using the zoom gizmo, the current zoom level is displayed as a percentage, providing
immediate feedback about the scale of the image.

Holding **Shift** while dragging the zoom gizmo enables more precise control.
Holding **Ctrl** snaps the zoom level to 10% increments, allowing consistent and
predictable adjustments.

## View Menu

Section anchor. ^rst-ecd25e4b9bc9cdbe

Also see [Navigating](../image/navigating.md) in the Image Editor.

**Frame Selected **NumpadPeriod****
Change the view so that all selected UV vertices are visible.

## 2D Cursor

Section anchor. ^rst-7941f451c9c2ec2a

Just like the [3D Viewport](../3dview/3d_cursor.md), the UV Editor has a Cursor
that you can jump to (**View → Center View to Cursor**). It can also serve as
a [pivot point](../3dview/controls/pivot_point/index.md) and a
[snapping target](../../modeling/meshes/uv/editing.md#^rst-8813448e420ab675).

To change the Cursor's position, either press **LMB** with the Cursor tool selected,
or **Shift-RMB** with any tool selected. You can also change the "Location X/Y" fields
in the *View* tab of the Sidebar, in either relative coordinates (0 to 1) or
[pixel coordinates](sidebar.md#^rst-027fb005ca3ddbe2).
In both cases, the lower left corner of the image serves as the origin (0, 0).

You can press **Shift-C** to move the Cursor to the center.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/uv/navigating.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/uv/navigating.html)
