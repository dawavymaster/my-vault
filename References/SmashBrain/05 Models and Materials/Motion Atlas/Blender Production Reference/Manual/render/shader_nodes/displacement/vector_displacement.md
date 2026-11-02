---
title: "Vector Displacement Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/shader_nodes/displacement/vector_displacement.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/displacement/vector_displacement.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/displacement/vector_displacement.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.ShaderNodeVectorDisplacement`. ^rst-b25c3eae0c082d22

# Vector Displacement Node

Section anchor. ^rst-9aa3b3cf918a37ab

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_ShaderNodeVectorDisplacement.webp).
> Figure option: :align: right
> Figure option: :alt: Vector Displacement Node.
The *Vector Displacement* node is used to displace the surface along arbitrary directions,
unlike the regular Displacement node which only displaces along the surface normal.

It is typically used to apply vector displacement maps created by other sculpting
software. Vector displacement maps can fully represent the high resolution detail to
be applied on a smooth base mesh, unlike regular displacement maps.

By default, Blender only uses [Bump Mapping](../../../glossary/index.md#^rst-9d3e8858380635a7) to render displacement.
However with true displacement, the rendered geometry will be physically displaced. To use true displacement
the [Displacement method](../../eevee/material_settings.md#^rst-65499772cf591017) must be set accordingly.

**Tip**
For best results when using true displacement,
the mesh must be subdivided finely to bring out the detail in the displacement texture.

**See also**
[Material Displacement](../../materials/components/displacement.md)
for more details on displacement workflows.

## Inputs

Section anchor. ^rst-ebb1e8a2fd9c394e

**Vector**
Vector specifying the displacement along three axes.
This is where a texture node can be connected.

Typically a baked vector displacement image texture is used.
For Object Space, RGB colors in the image are interpreted as an XYZ offset in object space.
For Tangent Space, R is an offset along the tangent, G along the normal and B along the bitangent.
**Midlevel**
Neutral displacement value that causes no displacement.
With the default 0.0, any lower values will cause the surfaces to be pushed inwards,
and any higher values will push them outwards.
**Scale**
Increase or decrease the amount of displacement.

## Properties

Section anchor. ^rst-aeeda93eecf3a99b

**Space**
Object Space maps work for static meshes, and will render slightly faster with less memory usage.
Tangent Space maps can be used for meshes that will be deformed, like animated characters,
so the displacement follows the deformation.

## Outputs

Section anchor. ^rst-0a6eec4d4c5a56f0

**Displacement**
Displacement offset to be connected into the Material Output.

## Examples

Section anchor. ^rst-c51806218284e352

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_vector_vector-displacement_example.jpg).
Regular and exaggerated vector displacement on a smooth base mesh.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/displacement/vector_displacement.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/shader_nodes/displacement/vector_displacement.html)
