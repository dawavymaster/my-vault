---
title: "Snake Hook"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: sculpt_paint/sculpting/brushes/snake_hook.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/brushes/snake_hook.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/brushes/snake_hook.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Snake Hook

Section anchor. ^rst-a44f12376151ea0f

**UI reference**
:Mode:      Sculpt Mode
:Brush:     **Sidebar → Tool → Brush Settings → Advanced → Brush Type**
Pulls vertices along with the movement of the brush to create long, snake-like forms.
During the stroke, geometry will be dynamically picked up & let go.

When the *Rake* setting is used,
the brush can also be used to rotate geometry via dragging.

## Brush Settings

Section anchor. ^rst-b6496a5869a8cc94

### General

Section anchor. ^rst-4ca8419d5dcce407

**Note**
More info at [sculpt-tool-settings-brush-settings-general](../../brush/brush_settings.md#^rst-f0f8d6600579aa33) brush settings
and on [sculpt-tool-settings-brush-settings-advanced](../../brush/brush_settings.md#^rst-31bebe4473bf7f9f) brush settings.

### Unique

Section anchor. ^rst-53cc8636f4ebc1e9

**Magnify**
Pulled geometry tends to lose volume along the stroke.
With *Magnify* value greater than 0.5 this is prevented.
More info at [Pinch/Magnify](../../brush/brush_settings.md#^rst-ad9f4641fad70573)

Reference anchor: `bpy.types.Brush.rake_factor`. ^rst-371cc4f3930479d2

**Rake**
Rotates geometry along the direction of the stroke.

Reference anchor: `bpy.types.Brush.snake_hook_deform_type`. ^rst-79a96071e03845a4

**Deformation**
Deformation type that is used by the brush.

**:Radius Falloff:**
Applies the brush falloff to the tip of the brush.
**:Elastic:**
Modifies the entire mesh using an [Elastic](../../../glossary/index.md#^rst-01ad06d617b83d46) deformation.
More info in the [Elastic Deform](elastic_deform.md) brush.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/brushes/snake_hook.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/sculpt_paint/sculpting/brushes/snake_hook.html)
