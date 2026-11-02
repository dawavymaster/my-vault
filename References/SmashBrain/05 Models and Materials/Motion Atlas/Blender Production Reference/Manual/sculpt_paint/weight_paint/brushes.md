---
title: "Weight Paint Brushes"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: sculpt_paint/weight_paint/brushes.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/weight_paint/brushes.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/weight_paint/brushes.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Weight Paint Brushes

Section anchor. ^rst-d93a7967d0cb759d

Reference anchor: `bpy.types.Brush.weight_brush_type`. ^rst-857ac24e7b6b1cb9

## Brush Types

Section anchor. ^rst-49f4554fc81c515a

See [Brush Type](../brush/brush_settings.md#^rst-def1f020e9ba1642).

Available brush types are listed below, together with brushes from the
*Essentials* asset library that use them.

**:Draw:**
Paints weight onto the affected vertices.

Brush Settings:

  - [bpy.types.Brush.blend](../brush/brush_settings.md#^rst-41316b081580f168)
  - [bpy.types.Brush.weight](../brush/brush_settings.md#^rst-cec56b322195ba77)
  - [bpy.types.Brush.size](../brush/brush_settings.md#^rst-126f9068700da9ee)
  - [bpy.types.Brush.strength](../brush/brush_settings.md#^rst-0ff5e442b3ac9440)

Brushes: Set Weight, Add Weight

**:Blur:**
Smooths the weights of adjacent vertices by reducing differences between them.
Strength controls how strongly the weights are smoothed.

Brush Settings:

  - [bpy.types.Brush.size](../brush/brush_settings.md#^rst-126f9068700da9ee)
  - [bpy.types.Brush.strength](../brush/brush_settings.md#^rst-0ff5e442b3ac9440)

Brushes: Blur

**:Average:**
Paints the average weight of the vertices under the brush.

Brush Settings:

  - [bpy.types.Brush.size](../brush/brush_settings.md#^rst-126f9068700da9ee)
  - [bpy.types.Brush.strength](../brush/brush_settings.md#^rst-0ff5e442b3ac9440)

Brushes: Average

**:Smear:**
Smudges weights by sampling them from the initial brush position and
dragging them across the surface.

Brush Settings:

  - [bpy.types.Brush.size](../brush/brush_settings.md#^rst-126f9068700da9ee)
  - [bpy.types.Brush.strength](../brush/brush_settings.md#^rst-0ff5e442b3ac9440)

Brushes: Smear

## Brush Assets

Section anchor. ^rst-23a719922e6a2448

### Add Weight

Section anchor. ^rst-1912a1e61cbf4640

Adds weight to vertices with a relatively low strength.
Uses the *Add* blend mode and accumulation, allowing repeated brush strokes
to progressively increase the weight.

### Average

Section anchor. ^rst-ff5acb50a4c42dbc

Smooths variations in weight by painting the average weight of the vertices
under the brush.

### Blur

Section anchor. ^rst-9b4b4a432aef5ded

Smooths the weights of adjacent vertices, reducing differences between them.
Uses accumulation with a low strength for gradual smoothing.

### Set Weight

Section anchor. ^rst-ecf1ea5f4932387a

Paints the specified weight onto vertices using the *Mix* blend mode.
Uses a constant falloff curve so the weight is applied uniformly within
the main area of the brush.

### Smear

Section anchor. ^rst-5e4c99ed815bbc8c

Smudges existing weights by sampling them from the initial brush position
and dragging them across the surface.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/weight_paint/brushes.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/sculpt_paint/weight_paint/brushes.html)
