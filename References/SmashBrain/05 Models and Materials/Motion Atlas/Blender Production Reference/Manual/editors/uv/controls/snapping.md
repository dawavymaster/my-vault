---
title: "Snapping"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/uv/controls/snapping.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/uv/controls/snapping.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/uv/controls/snapping.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Snapping

Section anchor. ^rst-88612f1ec66e954b

Snapping lets you easily align UV elements to others.
It can be toggled by clicking the magnet icon in the UV Editor's header,
or more temporarily by holding **Ctrl**.

This page is about the Snap header button; for the Snap menu,
see [UV Editing](../../../modeling/meshes/uv/editing.md#^rst-8813448e420ab675).

Reference anchor: `bpy.types.ToolSettings.snap_uv_element`. ^rst-703258eef42213e9

## Snap Target

Section anchor. ^rst-dd8068985818dbcc

**UI reference**
:Header:    **Snapping → Snap To**
:Shortcut:  **Shift-Ctrl-Tab**
**Increment**
Snaps to grid points.

This option snaps to an imaginary grid that starts at the selection's original location and has the same
resolution as the grid displayed in the editor. In other words, it lets you move the selection in
"increments" of the grid cell size.

**Grid**
Snaps to grid points.

**Vertex**
Snaps to the vertex that's closest to the mouse cursor.

## Additional Options

Section anchor. ^rst-dd1d966f600c5f44

**Snap Base **Vertex****
See [3D Viewport Snapping](../../3dview/controls/snapping.md#^rst-d62cb7e3a6db2d7a) for more information.

## Affect

Section anchor. ^rst-cba19d61f16a468c

Specifies which transformations are affected by snapping.
By default, snapping only happens while moving something,
but you can also enable it for rotating and scaling.

## Rotation Increment

Section anchor. ^rst-e11fba3f07fe86d7

Angle used in incremental snapping for the rotation operator.
The second value is the **Rotation Precision Increment**, used for finer transformations
and activated by default with the **Shift** key.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/uv/controls/snapping.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/uv/controls/snapping.html)
