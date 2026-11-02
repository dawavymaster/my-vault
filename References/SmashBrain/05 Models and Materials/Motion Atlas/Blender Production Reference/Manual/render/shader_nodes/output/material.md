---
title: "Material Output Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/shader_nodes/output/material.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/output/material.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/output/material.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.ShaderNodeOutputMaterial`. ^rst-0de3a2abadf1988d

# Material Output Node

Section anchor. ^rst-9f5125805cebd058

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_ShaderNodeOutputMaterial.webp).
> Figure option: :align: right
> Figure option: :alt: Material Output Node.
The *Material Output* node is used to output surface material information to a surface object.

## Inputs

Section anchor. ^rst-17811d4e6e40dd4f

**Surface**
Shading for the [surface](../../materials/components/surface.md) of the object.
**Volume**
Shading for the [volume](../../materials/components/volume.md) inside the object.
**Displacement**
Used to create bump mapping or actual subdivided [displacement](../../materials/components/displacement.md).
**Thickness **EEVEE****
Used to approximate the inner geometry structure of the object without heavy computation.
This is currently used for [Subsurface Scattering](../shader/sss.md),
[Translucent BSDF](../shader/translucent.md),
[Refraction BSDF](../shader/refraction.md), and the nodes containing these effects.

If no value is plugged into the output node,
a default thickness based on the smallest dimension of the object is used.
If a value is connected it will be used as object space thickness (i.e. scaled by object transform).
A value of zero will disable the thickness approximation and treat the object as having only one interface.

This output is only used by the EEVEE render engine.

**Note**
- The thickness is used to skip the inner part of the object.
- Refraction will not refract objects inside the thickness distance.
- Shadow casting object will not cast shadow within the thickness distance.

**Tip**
- For large or compound meshes (e.g. vegetation),
the thickness should be set to the thickness of individual parts (e.g. leaves, grass blades).
- Thickness can be baked to textures or custom attributes for more accurate result.

**See also**
[Thickness Mode](../../eevee/material_settings.md#^rst-9c31faf67dd0f90c) -- controls how the thickness value is used.
## Properties

Section anchor. ^rst-7589a3792e5a971a

**Target**
Render engine the input shaders are used for.
By default shaders are shared between Cycles and EEVEE,
with multiple output nodes specialized shader setups can be created for each.

## Outputs

Section anchor. ^rst-57cd825442e82772

This node has no outputs.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/output/material.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/shader_nodes/output/material.html)
