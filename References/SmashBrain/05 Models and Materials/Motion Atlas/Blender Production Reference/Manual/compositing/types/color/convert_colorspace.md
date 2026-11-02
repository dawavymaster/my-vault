---
title: "Convert Colorspace Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: compositing/types/color/convert_colorspace.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/color/convert_colorspace.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/color/convert_colorspace.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Compositor Nodes; Color Space
Reference anchor: `bpy.types.CompositorNodeConvertColorSpace`. ^rst-82d438f3a6269c68

# Convert Colorspace Node

Section anchor. ^rst-df30a1eb6c22985f

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_CompositorNodeConvertColorSpace.webp).
> Figure option: :align: right
> Figure option: :alt: Color Space Node.
The *Convert Colorspace* node converts images between [color spaces](../../../glossary/index.md#^rst-cfa5ec2cb224adbe).

**Note**
Images are already automatically converted into linear color space unless specified in the image's
[Color Space](../../../editors/image/image_settings.md#^rst-8c00008f6943d5dc) option.

## Inputs

Section anchor. ^rst-5a5f0c955a473853

**Image**
Standard color input.

## Properties

Section anchor. ^rst-a02d65067e7aa069

**From, To**
The color space of the input image and the color space to convert it to.

The list of color spaces depends on the active [OCIO config](../../../render/color_management/opencolorio.md#^rst-d00792367982dbd6).
The default supported color spaces are described in detail here:
[Default OpenColorIO Configuration](../../../render/color_management/color_spaces.md#^rst-d9e160ff99903b4e)

## Outputs

Section anchor. ^rst-150843fd17d35476

**Image**
Standard color output.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/color/convert_colorspace.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/compositing/types/color/convert_colorspace.html)
