---
title: "Editing Vertex Paint Colors"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: sculpt_paint/vertex_paint/editing.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/vertex_paint/editing.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/vertex_paint/editing.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Editing Vertex Paint Colors

Section anchor. ^rst-8964c3312a51e66e

Reference anchor: `bpy.ops.paint.vertex_color_smooth`. ^rst-26ae4422c604c91c

## Smooth Vertex Colors

Section anchor. ^rst-8b3f1235f3c5e2f7

**UI reference**
:Mode:      Vertex Paint Mode
:Menu:      **Paint → Smooth Vertex Colors**
Smooth colors across vertices.

Reference anchor: `bpy.ops.paint.vertex_color_dirt`. ^rst-58e290cbea2b9d24

## Dirty Vertex Colors

Section anchor. ^rst-77b8ff6692813ed9

**UI reference**
:Mode:      Vertex Paint Mode
:Menu:      **Paint → Dirty Vertex Colors**
Generate a dirt map gradient based on cavity.

**Blur Strength**
Blur strength per iteration.
**Blur Iterations**
Number of times to blur the colors (higher blurs more).
**Highlight Angle**
Clamps the angle for convex areas of the mesh.
Lower values increase the contrast but can result in clamping.
90 means flat, 180 means infinitely pointed.
**Dirt Angle**
Clamps the angle for concave areas of the mesh.
Higher values increase the contrast but can result in clamping.
90 means flat, 0 means infinitely deep.
**Dirt Only**
When active it won't calculate cleans for convex areas.
**Normalize**
Choose optimal contrast by effectively lowering
*Highlight Angle* and increasing *Dirt Angle* automatically.
Disabling *Normalize* allows getting consistent results across multiple objects.

Reference anchor: `bpy.ops.paint.vertex_color_from_weight`. ^rst-68c06ab2f1bd9673

## Vertex Color from Weight

Section anchor. ^rst-cb8e9a9194946f5f

**UI reference**
:Mode:      Vertex Paint Mode
:Menu:      **Paint → Vertex Color from Weight**
Converts the active weight into grayscale colors.

Reference anchor: `bpy.ops.paint.vertex_color_invert`. ^rst-6f5ad915a029e179

## Invert

Section anchor. ^rst-8be56a8a71011dae

**UI reference**
:Mode:      Vertex Paint Mode
:Menu:      **Paint → Invert**
Invert RGB values.

Reference anchor: `bpy.ops.paint.vertex_color_levels`. ^rst-c7319f786ba544ba

## Levels

Section anchor. ^rst-1f06a1bf77fe7ef9

**UI reference**
:Mode:      Vertex Paint Mode
:Menu:      **Paint → Levels**
Adjust the levels of the selected vertices.

Reference anchor: `bpy.ops.paint.vertex_color_hsv`. ^rst-a2611e4d7abec3ef

## Hue/Saturation/Value

Section anchor. ^rst-bac9024ba5eafa24

**UI reference**
:Mode:      Vertex Paint Mode
:Menu:      **Paint → Hue/Saturation/Value**
Adjust the HSV values of the selected vertices.

Reference anchor: `bpy.ops.paint.vertex_color_brightness_contrast`. ^rst-ad19e688937badc3

## Brightness/Contrast

Section anchor. ^rst-96c30136329d978a

**UI reference**
:Mode:      Vertex Paint Mode
:Menu:      **Paint → Brightness/Contrast**
Adjust the brightness/contrast of the selected vertices.

Reference anchor: `bpy.ops.paint.vertex_color_set`. ^rst-08e1980ac5c50e99

## Set Vertex Colors

Section anchor. ^rst-21f23c2b7c6f68b2

**UI reference**
:Mode:      Vertex Paint Mode
:Menu:      **Paint → Set Vertex Colors**
:Shortcut:  **Ctrl-X**
Fill the active Color Attribute with the current paint color.

**Affect Alpha**
Set color completely opaque instead of reusing existing alpha.

## Sample Color

Section anchor. ^rst-850db7e9cf4af468

**UI reference**
:Mode:      Vertex Paint Mode
:Menu:      **Paint → Sample Color**
:Shortcut:  **Shift-X**, **Shift-Ctrl-X**
Samples a color from the viewport and assigns it to the active
[Paint](../sculpting/brushes/paint.md) brush.

When invoking the operator from a menu (instead of using a shortcut),
you can click and drag across multiple colors to sample their average.

This allows quickly matching the brush color to existing painted details
directly on the model.

- Press **Shift-X** to sample a color at the mouse cursor position.
- Press **Shift-Ctrl-X** to sample the **merged viewport color**,
including lighting, shading, and all visible layers.

The sampled color becomes the primary color of the active Paint brush.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/vertex_paint/editing.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/sculpt_paint/vertex_paint/editing.html)
