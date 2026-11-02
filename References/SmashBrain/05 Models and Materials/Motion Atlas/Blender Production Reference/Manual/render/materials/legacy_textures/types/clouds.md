---
title: "Clouds"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/materials/legacy_textures/types/clouds.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/materials/legacy_textures/types/clouds.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/materials/legacy_textures/types/clouds.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.types.CloudsTexture`. ^rst-e2a84d2ad9f1a8b8

# Clouds

Section anchor. ^rst-1936500c9da271a9

Clouds represent Perlin noise. In addition, each noise-based Blender texture
(with the exception of Voronoi and simple noise) has a *Noise Basis* setting that allows
the user to select which algorithm is used to generate the texture. This is often used for
Clouds, Fire, Smoke. Well-suited to be used as a Bump map, giving an overall irregularity to the material.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_materials_legacy-textures_types_clouds_panel.png).
Clouds Texture panels.

## Options

Section anchor. ^rst-d1f53f98dfb7a676

**Type**
*Soft* or *Hard*, changes contrast and sharpness.
**Color**
- :Grayscale: The standard noise, gives a floating-point intensity value.
- :Color: The noise gives an RGB value.
**Size**
The dimension of the Noise table.
**Depth**
The depth of the *Clouds* calculation.
A higher number results in a long calculation time, but also in finer details.
**Nabla**
Size of the derivative offset used for calculating surface normals.
Smaller values give more precision, larger values are smoother/faster.
This is mostly relevant when the texture is used in displacement or bump channels.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/materials/legacy_textures/types/clouds.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/materials/legacy_textures/types/clouds.html)
