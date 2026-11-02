---
title: "Settings"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/materials/settings.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/materials/settings.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/materials/settings.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Settings

Section anchor. ^rst-5ab88539f5e8c52c

**UI reference**
:Panel:     **Material → Settings**
## Renderer Settings

Section anchor. ^rst-6b05d99ccc14e226

While shading nodes control the appearance, these settings control the quality and algorithms
that each renderer uses to render the material.

- [EEVEE specific settings](../eevee/material_settings.md)
- [Cycles specific settings](../cycles/material_settings.md)

## Pass Index

Section anchor. ^rst-56355b41822a92c3

Reference anchor: `bpy.types.Material.pass_index`. ^rst-34c58bc496b06b78

**Pass Index**
Index number for the *Material Index* [render pass](../layers/passes.md).
This can be used to give a mask to a material and then be read with
the [ID Mask Node](../../compositing/types/mask/id_mask.md) in the Compositor.

**Note**
[Volume Objects](../../modeling/volumes/introduction.md) are not supported.
Reference anchor: `render-materials-settings-viewport-display`. ^rst-97fa01e64e4900fb

## Viewport Display

Section anchor. ^rst-7917ce2c993f2a89

These settings control the 3D Viewport display in solid shading.
They provide a faster alternative to full shader nodes,
which may be too heavy or distracting for tasks like modeling, layout or sculpting.

Reference anchor: `bpy.types.Material.diffuse_color`. ^rst-858d5fd253c109f7

**Color**
Diffuse or metal surface color.

Reference anchor: `bpy.types.Material.metallic`. ^rst-66d94365af79ba8d

**Metallic**
Blends between a non-metallic and metallic material model.
A value of 1.0 gives a fully specular reflection tinted with the base color,
without diffuse reflection or transmission.
At 0.0 the material consists of a diffuse or transmissive base layer, with a specular reflection layer on top.

Reference anchor: `bpy.types.Material.roughness`. ^rst-d026e5e4860104d9

**Roughness**
Specifies microfacet roughness of the surface for metal and specular reflection.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/materials/settings.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/materials/settings.html)
