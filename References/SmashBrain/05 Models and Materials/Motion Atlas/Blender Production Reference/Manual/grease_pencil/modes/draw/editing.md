---
title: "Drawing Operations"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: grease_pencil/modes/draw/editing.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/draw/editing.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/draw/editing.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Drawing Operations

Section anchor. ^rst-4df88128287b91c0

## Active Layer

Section anchor. ^rst-813f74b917b71fbc

**UI reference**
:Mode:      Draw Mode
:Menu:      **Draw → Active Layer**
:Shortcut:  **Y**
Select the active layer.

## Animation

Section anchor. ^rst-a81e0f165f1e2fe6

**UI reference**
:Mode:      Draw Mode
:Menu:      **Draw → Animation**
:Shortcut:  **I**
The stroke animation operations are described in the [Animation](../../animation/tools.md) section.

## Interpolate Sequence

Section anchor. ^rst-096544f93f585f1b

**UI reference**
:Mode:      Draw Mode
:Menu:      **Draw → Interpolate Sequence**
See [bpy.ops.grease_pencil.interpolate_sequence](../../animation/tools.md#^rst-e86b689cb5ee042d).

Reference anchor: `bpy.ops.grease_pencil.erase_lasso`. ^rst-a0c3f6fbc894376b

## Erase Lasso

Section anchor. ^rst-677c6022a0d06b57

**UI reference**
:Mode:      Draw Mode
:Shortcut:  **Ctrl-Alt-RMB**
The *Erase Lasso* operator erases all Grease Pencil strokes within a freeform selection.

- Press and hold **Ctrl-Alt-RMB**, then draw a lasso shape around the area you want to erase.
- Release the mouse button to apply the eraser.
- Only points within the lasso region are removed.

Reference anchor: `bpy.ops.grease_pencil.erase_box`. ^rst-08af6033312e5a4b

## Box Erase

Section anchor. ^rst-a526f4252e9066df

**UI reference**
:Mode:      Draw Mode
:Shortcut:  **B**
The *Box Erase* operator erases all Grease Pencil strokes within a rectangular selection.

- Press **B**, then click and drag to define a rectangular area.
- Release the mouse button to apply the eraser.
- All points of strokes within the box are removed.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/draw/editing.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/grease_pencil/modes/draw/editing.html)
