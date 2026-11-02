---
title: "Marble"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/materials/legacy_textures/types/marble.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/materials/legacy_textures/types/marble.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/materials/legacy_textures/types/marble.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.types.MarbleTexture`. ^rst-077338dedb7b8d93

# Marble

Section anchor. ^rst-b637fa667f0e6f71

The marble texture is used to generate marble, fire, or noise with a structure.
Bands are generated based on the sine, saw, or triangular formula and noise turbulence.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_materials_legacy-textures_types_marble_panel.png).
Marble Texture panels.

## Options

Section anchor. ^rst-c49407a0e5fe10be

**Marble Type**
Three settings for soft to more clearly defined *Marble*.

Soft, Sharp, Sharper
**Noise basis**
Shape of wave to produce bands.

Sine, Saw, Triangle
**Noise Type**
The noise function works with two methods.

Soft, Hard
**Size**
The dimensions of the noise table.
**Depth**
The depth of the *Marble* calculation.
A higher value results in greater calculation time, but also in finer details.
**Turbulence**
The turbulence of the sine bands.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/materials/legacy_textures/types/marble.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/materials/legacy_textures/types/marble.html)
