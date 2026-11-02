---
title: "Settings"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: grease_pencil/properties/strokes.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/properties/strokes.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/properties/strokes.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Settings

Section anchor. ^rst-5ab88539f5e8c52c

General settings for Grease Pencil strokes.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_properties_strokes_panel.png).
> Figure option: :align: center
Settings panel.

Reference anchor: `bpy.types.GreasePencil.stroke_depth_order`. ^rst-9e68d6d6cd1582d2

**Stroke Depth Order**
Defines how the strokes are ordered in 3D space (for objects not displayed *In Front*).

**:2D Layers:**
The Strokes drawing order respect the order of the 2D layers list (top to bottom)
and ignores the real position of the strokes in 3D space.
See [2D Layers](layers.md) for more information.

**Note**
This setting also affects how different Grease Pencil objects are composited together in the scene.
For objects that use 2D layer ordering,
their depth in the scene is based on **the midpoint of the bounding box**.
This midpoint defines a plane facing the camera which is the depth that object will be rendered at.

**Tip**
When using 2D ordering, try to keep the Grease Pencil object mostly flat
to ensure it is correctly depth composited!

**:3D Location:**
The strokes drawing order is based on the stroke location in 3D space.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_properties_strokes_depth-order-2d.png).
> Figure option: :width: 320px
Blue, Green and Red strokes in three different layers using 2D Layers depth order.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_properties_strokes_depth-order-3d.png).
> Figure option: :width: 320px
Blue, Green and Red strokes in three different layers using 3D Location depth order.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/properties/strokes.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/grease_pencil/properties/strokes.html)
