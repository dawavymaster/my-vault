---
title: "Draw"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: sculpt_paint/sculpting/brushes/draw.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/brushes/draw.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/brushes/draw.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Draw

Section anchor. ^rst-f05819b07f2d3543

**UI reference**
:Mode:      Sculpt Mode
:Brush:     **Sidebar → Tool → Brush Settings → Advanced → Brush Type**
Moves vertices inward or outward, based the average vertex normals within the brush radius.
This is a very default behavior for sculpting and can be used in most cases.

It is common to use this particular brush with heavy customization for creating many custom brushes.

## Brush Settings

Section anchor. ^rst-3a6dd85358d522db

**Note**
More info at [sculpt-tool-settings-brush-settings-general](../../brush/brush_settings.md#^rst-f0f8d6600579aa33) brush settings
and on [sculpt-tool-settings-brush-settings-advanced](../../brush/brush_settings.md#^rst-31bebe4473bf7f9f) brush settings.

## VDM Displacement

Section anchor. ^rst-932c09c1aa2f431b

*Vector Displacement Maps* are supported for the *Draw* brush to insert complex & overhanging shapes.
Unlike regular displacement, this uses all 3 color channels of the image
to displace geometry in three directions instead of just one.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_sculpt_vdm_example.png).
> Figure option: :width: 580px
An example of various VDM brushes used on a smooth head from the official demo file.

[Download the demo file ](https://www.blender.org/download/demo-files/#sculpting)
for more information and to try the feature out.

To use this feature, enable [Vector Displacement](../../brush/texture.md#^rst-82b3693c132698f7) in the texture
panel. All [stroke methods](../../brush/stroke.md#^rst-5d7349f7df38a1a3) are supported, but the recommended behavior is
*Anchored*.

Ideal images for vector displacement are open EXR files
with [color clamping](../../../render/materials/legacy_textures/colors.md) disabled.

**Note**
This feature is only supported with Area Plane mapping.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/brushes/draw.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/sculpt_paint/sculpting/brushes/draw.html)
