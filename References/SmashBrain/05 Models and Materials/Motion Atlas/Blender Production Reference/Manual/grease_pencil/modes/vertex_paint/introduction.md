---
title: "Introduction"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: grease_pencil/modes/vertex_paint/introduction.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/vertex_paint/introduction.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/vertex_paint/introduction.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Introduction

Section anchor. ^rst-f9f3ac60d58e51b9

Vertex Painting is a simple way of painting color onto a Grease Pencil object,
by directly manipulating the color of points/vertices, rather than use only the materials base color.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modes_vertex-paint_introduction_sample.png).
Stroke with original base material color (left) and with vertex painting (right).

When a point is painted, the color of the points is mixing with the base material color according to
the settings of the brush.

**Note**
A vertex in Grease Pencil is called point. Point and vertex names are equivalent.

## Vertex Paint Mode

Section anchor. ^rst-f7088cc6ce99fbf8

Vertex Paint Mode is selected from the *Mode* menu in the 3D Viewport header.
Once Vertex Paint Mode is activated, the Toolbar of the 3D Viewport will change to Vertex Paint Mode specific panels.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modes_vertex-paint_introduction_mode-selector.png).
3D Viewport Mode selector set to Vertex Paint Mode.

## Vertex Paint Options

Section anchor. ^rst-de62efc7d84148df

Reference anchor: `bpy.types.ToolSettings.use_gpencil_vertex_select_mask_stroke`. ^rst-4cd8a9edffedfd20

**Selection Mask**
Vertex Paint Mode in Grease Pencil allows you to select points or strokes to restrict the effect
of the painting tools to only a certain areas of your drawing.

You can use the selection tools in the Toolbar for a quick selections.

You can restrict painting only on the selected points or strokes with the Selection mode toggle.
The three modes can be toggled with **1**, **2**, or **3** respectively.

**Multiframe**
Sometimes you may need to modify several frames at the same time with the painting tools.

You can activate multiframe editing with the Multiframe button next to the modes selector (faded lines icon).
See [Multiframe](../../multiframe.md) for more information.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/vertex_paint/introduction.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/grease_pencil/modes/vertex_paint/introduction.html)
