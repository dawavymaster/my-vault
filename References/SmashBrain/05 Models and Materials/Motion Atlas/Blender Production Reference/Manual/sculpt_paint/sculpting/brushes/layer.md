---
title: "Layer"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: sculpt_paint/sculpting/brushes/layer.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/brushes/layer.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/brushes/layer.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Layer

Section anchor. ^rst-1ae4c4cc90666a69

**UI reference**
:Mode:      Sculpt Mode
:Brush:     **Sidebar → Tool → Brush Settings → Advanced → Brush Type**
This brush is similar to [Draw](clay.md),
except that the height capped.
This creates the appearance of a flat layer.

It is recommended to use the [Persistent](layer.md#^rst-1c445af6803c32bb) setting
and regularly [Set Persistent Base](layer.md#^rst-d0ac5cdf9ee6f43f),
so that multiple strokes to not add on top of each other.

## Brush Settings

Section anchor. ^rst-8b4a3fd4b301dace

### General

Section anchor. ^rst-d66009ea9c0053fb

**Hardness**
Higher by default to ensure the profile of layers is more noticeable.
More info at [Hardness](../../brush/shape.md#^rst-749ba45034eb2782)

**Note**
More info at [sculpt-tool-settings-brush-settings-general](../../brush/brush_settings.md#^rst-f0f8d6600579aa33) brush settings
and on [sculpt-tool-settings-brush-settings-advanced](../../brush/brush_settings.md#^rst-31bebe4473bf7f9f) brush settings.

### Unique

Section anchor. ^rst-6c9b185850712238

Reference anchor: `bpy.types.Brush.height`. ^rst-d33b96b80cad8ef4

**Height**
The fixed height of each stroke. This is measured using the [scene scale](../../../scene_layout/scene/properties.md#^rst-3ab5241fe57a1da1),
so it is consistent no matter the amount of zoom or object size.

Reference anchor: `bpy.types.Brush.use_persistent`. ^rst-1c445af6803c32bb

**Persistent**
This will ensure that multiple strokes use the same height, as if sculpting a single layer.

Reference anchor: `bpy.ops.sculpt.set_persistent_base`. ^rst-d0ac5cdf9ee6f43f

**Set Persistent Base**
This button resets a new base so that you can sculpt new layer.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/brushes/layer.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/sculpt_paint/sculpting/brushes/layer.html)
