---
title: "Blend"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/materials/legacy_textures/types/blend.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/materials/legacy_textures/types/blend.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/materials/legacy_textures/types/blend.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.types.BlendTexture`. ^rst-bd71631c51d4340a

# Blend

Section anchor. ^rst-1e5179cadad3815c

The Blend texture generates a smoothly interpolated progression.
This is one of the most frequently used procedural textures.
You can use blend textures to blend other textures together (with *Stencil*),
or to create nice effects (especially with the *Mapping: Normal* trick).

**Note**
Remember that if you use a ramp to create a custom blending, you may have to use *No RGB*,
if the *Mapping* value needs an intensity input.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_materials_legacy-textures_types_blend_panel.png).
Blend Texture panels.

## Options

Section anchor. ^rst-f32aef9289545e41

**Progression**
Profile of blend.

**Linear**
A linear progression.

**Quadratic**
A quadratic progression.
**Easing**
A flowing, nonlinear progression.
**Diagonal**
A diagonal progression.
**Spherical**
A progression with the shape of a three-dimensional ball.
**Quadratic Sphere**
A quadratic progression with the shape of a three-dimensional ball.
**Radial**
A radial progression: *Horizontal* / *Vertical*.
The direction of the progression is flipped a quarter turn.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/materials/legacy_textures/types/blend.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/materials/legacy_textures/types/blend.html)
