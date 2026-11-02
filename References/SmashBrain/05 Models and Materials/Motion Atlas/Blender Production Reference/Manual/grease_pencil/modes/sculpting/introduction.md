---
title: "Introduction"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: grease_pencil/modes/sculpting/introduction.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/sculpting/introduction.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/sculpting/introduction.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Introduction

Section anchor. ^rst-f9f3ac60d58e51b9

*Sculpt Mode* is similar to *Edit Mode* in that it is used to alter the shape of a drawing,
but Sculpt Mode uses a very different workflow:
Instead of dealing with individual elements (points and edit lines),
an area of the model is altered using a brush.
In other words, instead of selecting a group of points,
Sculpt Mode manipulates the drawing in the brush region of influence.

## Sculpt Mode

Section anchor. ^rst-22c04dc9936ad81a

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modes_sculpting_introduction_mode-selector.png).
3D Viewport Mode selector: Sculpt Mode.

Sculpt Mode is selected from the *Mode* menu in the 3D Viewport header.
Once Sculpt Mode is activated, the Toolbar of the 3D Viewport will change to
Sculpt Mode specific panels.
A red circle will appear and follow the location of the cursor in the 3D Viewport.

## Sculpting Options

Section anchor. ^rst-c35aaa294f1cb978

Reference anchor: `bpy.types.ToolSettings.use_gpencil_select_mask_segment`. ^rst-f4def0a47a300da1

**Selection Mask**
Sculpt Mode in Grease Pencil allows you to select points or strokes to restrict the effect
of the sculpting tools to only a certain areas of your drawing.

You can use the selection tools in the Toolbar for a quick selection.
You can restrict sculpting only on the selected points or strokes with the Selection mode buttons.
The three modes can be toggled with **1**, **2**, or **3** respectively.

**Multiframe**
Sometimes you may need to modify several frames at the same time with the sculpting tools.

You can activate multiframe editing with the Multiframe button next to the modes selector (faded lines icon).
See [Multiframe](../../multiframe.md) for more information.

## Auto-Masking

Section anchor. ^rst-77b0b0adc54efeaa

**UI reference**
:Menu:      **Header → Auto-Masking**
:Shortcut:  **Shift-Alt-A**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modes_sculpting_introduction_auto-masking.png).
Auto-Masking settings.

These properties automatically mask geometry based on stroke, layers and materials under the cursor.
It's a quick alternative to frequent manual masking.
These masks are initialized on every new tool usage. They are also never visible as an overlay.

These properties can be accessed via a [bpy.types.UIPieMenu](../../../interface/controls/buttons/menus.md#^rst-95d4c7eb5621a67b) by pressing **Shift-Alt-A**.

All auto-masking modes can be combined, which makes the generated auto-mask more specific.
For example it's possible to auto-mask strokes that use specific layer and material while excluding others.

Reference anchor: `bpy.types.GPencilSculptSettings.use_automasking_stroke`. ^rst-3c2c44bdaac8b089

**Stroke**
Only strokes that are under the cursor when you started the tool are affected.

Reference anchor: `bpy.types.GPencilSculptSettings.use_automasking_layer_stroke`. ^rst-ff438eec7e240960

**Layer**
Only strokes on the same layers that are under the cursor when you started the tool are affected.

Reference anchor: `bpy.types.GPencilSculptSettings.use_automasking_material_stroke`. ^rst-f5c087dc01e4b74a

**Material**
Only materials with the same material that are under the cursor when you started the tool are affected.

Reference anchor: `bpy.types.GPencilSculptSettings.use_automasking_layer_active`. ^rst-da939a5e3c711084

**Active Layer**
Only the strokes on the active layer are affected.

Reference anchor: `bpy.types.GPencilSculptSettings.use_automasking_material_active`. ^rst-e346dcb485eb4fd3

**Active Material**
Only the strokes with the active material are affected.

## Keyboard Shortcuts

Section anchor. ^rst-fe256cb4bd2f8e59

- Invert stroke toggle **Ctrl**
- Change active material **U**

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/sculpting/introduction.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/grease_pencil/modes/sculpting/introduction.html)
