---
title: "Colors"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/materials/legacy_textures/colors.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/materials/legacy_textures/colors.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/materials/legacy_textures/colors.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Colors

Section anchor. ^rst-24ce464e080d58ce

The color of a texture can be modified with the *Brightness*, *Contrast*,
and *Saturation* buttons. All textures with RGB values, including
*Images* and *Environment Maps*, may be modified with the RGB sliders.

**Clamp**
Set negative texture RGB and intensity values to zero,
for some uses like displacement this option can be disabled to get the full range.

**Multiply R, G, B**
Tint the color of a texture by brightening each red, green and blue channel.

**Brightness**
Change the overall brightness/intensity of the texture.

Reference anchor: `bpy.types.Texture.contrast`. ^rst-1d852aa02b413b6b

**Contrast**
Change the contrast of the texture.

**Saturation**
Change the saturation of the texture.

## Color Ramp

Section anchor. ^rst-512e4c9e91a21fbb

Activates a color ramp which allows you to remap the colors of a texture to new ones.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/materials/legacy_textures/colors.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/materials/legacy_textures/colors.html)
