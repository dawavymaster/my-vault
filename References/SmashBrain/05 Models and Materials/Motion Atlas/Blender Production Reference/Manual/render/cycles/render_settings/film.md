---
title: "Film"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/cycles/render_settings/film.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/render_settings/film.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/render_settings/film.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Film

Section anchor. ^rst-5c2e5a967c3c7fde

**UI reference**
:Panel:     **Render → Film**
Reference anchor: `bpy.types.CyclesRenderSettings.film_exposure`. ^rst-452b1ff73912c9a7

**Exposure**
This can be used to change the brightness of an image.
Different than the *Exposure* option found in the [Color management](../../color_management/displays_views.md#^rst-de9beb5f690a2590) panel,
this exposure option works *on the data* while the Color management exposure is on the *view transform*.

## Pixel Filter

Section anchor. ^rst-8e32eb3da0a914e7

Due to limited resolution of images and computer screens, pixel filters are needed to avoid [Aliasing](../../../glossary/index.md#^rst-5d4bb9a85f27ec13).
This is achieved by slightly blurring the image to soften edges.

Reference anchor: `bpy.types.CyclesRenderSettings.pixel_filter_type`. ^rst-0d06a285c460094c

**Type**
Pixel Filtering algorithm to use.

- :Box: No filter.
- :Gaussian: Smooth filter.
- :Blackman-Harris: Default filter with a better balance between smoothness and detail preservation.

Reference anchor: `bpy.types.CyclesRenderSettings.filter_width`. ^rst-949d72332dbc462b

**Width**
Lower values give more crisp renders, higher values are softer and reduce aliasing.

Reference anchor: `bpy.types.RenderSettings.film_transparent`. ^rst-887321f917f130b8

## Transparent

Section anchor. ^rst-cd52d8faf339e585

Render the background transparent, for compositing the image over another background after rendering.

Reference anchor: `bpy.types.CyclesRenderSettings.film_transparent_glass`. ^rst-e6f1446ca3481c29

**Transparent Glass**
Render transmissive surfaces as transparent, for compositing glass over another background.

Reference anchor: `bpy.types.CyclesRenderSettings.film_transparent_roughness`. ^rst-9fcb6a13f59eb31d

**Roughness Threshold**
For transparent glass, keep surfaces with roughness above the threshold opaque.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/render_settings/film.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/cycles/render_settings/film.html)
