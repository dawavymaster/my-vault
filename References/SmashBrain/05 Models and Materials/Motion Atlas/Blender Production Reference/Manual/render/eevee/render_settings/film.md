---
title: "Film"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/eevee/render_settings/film.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/eevee/render_settings/film.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/eevee/render_settings/film.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Film

Section anchor. ^rst-5c2e5a967c3c7fde

**Filter Size**
Due to limited resolution of images and computer screens, pixel filters are needed to avoid [Aliasing](../../../glossary/index.md#^rst-5d4bb9a85f27ec13).
This is achieved by slightly blurring the image to soften edges.

This Setting controls how much the image is softened;
lower values give more crisp renders, higher values are softer and reduce aliasing.

**Transparent**
Render the background transparent, for compositing the image over another background after rendering.

Reference anchor: `bpy.types.SceneEEVEE.use_overscan`. ^rst-d6b7053c06599cf2

Reference anchor: `bpy.types.SceneEEVEE.overscan_size`. ^rst-61b79055bd6e4ca5

**Overscan**
Percentage of the render size to add to the internal render buffer.
This will have a serious impact on performance but can fix
render glitches around the perimeter of the rendered image.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/eevee/render_settings/film.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/eevee/render_settings/film.html)
