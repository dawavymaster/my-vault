---
title: "Editing Vertex Paint Colors"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: grease_pencil/modes/vertex_paint/editing.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/vertex_paint/editing.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/vertex_paint/editing.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Editing Vertex Paint Colors

Section anchor. ^rst-8964c3312a51e66e

Reference anchor: `bpy.ops.grease_pencil.vertex_color_set`. ^rst-6c8285d9cad74593

## Set Color Attribute

Section anchor. ^rst-5ca422007b9ba005

**UI reference**
:Mode:      Vertex Paint Mode
:Menu:      **Paint → Set Color Attribute**
Sets the [active color](tool_settings/brush.md#^rst-59a5d28c1bd2b371) to all selected vertices.

Reference anchor: `bpy.ops.grease_pencil.stroke_reset_vertex_color`. ^rst-0a96229007d740bf

## Reset Vertex Color

Section anchor. ^rst-5443fd07c779e8c0

**UI reference**
:Mode:      Vertex Paint Mode
:Menu:      **Paint → Reset Vertex Color**
Removes the Color Attribute information of the active strokes,
if no strokes are selected, all strokes are reset.

Reference anchor: `bpy.ops.grease_pencil.vertex_color_invert`. ^rst-9f9e56360c58d2f6

## Invert

Section anchor. ^rst-bd24bc641c900a46

**UI reference**
:Mode:      Vertex Paint Mode
:Menu:      **Paint → Invert**
Invert RGB values.

Reference anchor: `bpy.ops.grease_pencil.vertex_color_levels`. ^rst-b29666dbefb1f8f6

## Levels

Section anchor. ^rst-530bf6d30c4795c4

**UI reference**
:Mode:      Vertex Paint Mode
:Menu:      **Paint → Levels**
Adjust the levels of Color Attributes.

Reference anchor: `bpy.ops.grease_pencil.vertex_color_hsv`. ^rst-63d6001966008c67

## Hue/Saturation/Value

Section anchor. ^rst-1db7e9a2f2952b42

**UI reference**
:Mode:      Vertex Paint Mode
:Menu:      **Paint → Hue/Saturation/Value**
Adjust the color's HSV values.

Reference anchor: `bpy.ops.grease_pencil.vertex_color_brightness_contrast`. ^rst-99f6ddfa7391c9e7

## Brightness/Contrast

Section anchor. ^rst-77d1761facd56516

**UI reference**
:Mode:      Vertex Paint Mode
:Menu:      **Paint → Brightness/Contrast**
Adjust the color's brightness/contrast.

## Sample Color

Section anchor. ^rst-ff0026d430a84abe

**UI reference**
:Mode:      Vertex Paint Mode
:Menu:      **Paint → Sample Color**
:Shortcut:  **Shift-X**
> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/vertex_paint/editing.rst#L94).

Samples a color from the viewport and assigns it to the active
[Paint](../../../sculpt_paint/sculpting/brushes/paint.md) brush.

When invoking the operator from a menu (instead of using a shortcut),
you can click and drag across multiple colors to sample their average.

This allows quickly matching the brush color to existing painted details
directly on the model.

- Press **Shift-X** to sample a color at the mouse cursor position.

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/vertex_paint/editing.rst#L107).

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/vertex_paint/editing.rst#L108).

The sampled color becomes the primary color of the active Paint brush.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/vertex_paint/editing.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/grease_pencil/modes/vertex_paint/editing.html)
