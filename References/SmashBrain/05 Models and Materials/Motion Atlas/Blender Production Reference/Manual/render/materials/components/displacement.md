---
title: "Displacement"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/materials/components/displacement.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/materials/components/displacement.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/materials/components/displacement.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Displacement

Section anchor. ^rst-d589627b3dc3170d

Detail can be added to the shape of a surface with displacement shaders.

To create displacement, connect a [Displacement](../../shader_nodes/displacement/displacement.md)
or [Vector Displacement](../../shader_nodes/displacement/vector_displacement.md) node
to the displacement input of the Material Output node. Procedural, painted or baked textures can
then be connected to these nodes.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_materials_components_displacement_node-setup.png).
Typical displacement node setup.

Three displacement methods exist, with varying accuracy, performance and memory usage.
The displacement method can be set per material in the
[Material Settings](../../eevee/material_settings.md#^rst-65499772cf591017).

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_materials_components_displacement_example.jpg).
Bump only, displacement only, and displacement and bump combined.

## Bump Only

Section anchor. ^rst-9c9c66ec1c90c35f

The least accurate but most memory efficient method is bump mapping.
This method does not actually alter the mesh surface, but merely changes the shading to make it seem so.

Bump maps are often used to add smaller details on a model, for example pores or wrinkles on skin.

For baked bump maps, 8-bit images are commonly used. However, 16 or 32-bit float maps can provide
better looking results. When using image textures use Cubic interpolation to avoid stepping artifacts,
these are more visible for bump maps than other types of textures.

**Important**
Because bump mapping is a fake effect, it can cause artifacts if the actual shape of the geometry
is too different from the bump mapped shape. If this happens the strength of bump mapping should
be reduced or actual displacement should be used.

## Displacement Only

Section anchor. ^rst-19c43266c33ddbe3

The most accurate and memory intensive displacement method is to apply true displacement to
the mesh surface.

It requires the mesh to be finely subdivided, which can be memory intensive.
[Adaptive Subdivision](../../../modeling/modifiers/generate/subdivision_surface.md#^rst-475464a8abd7ccbf) is the best way
to subdivide the mesh, so that exactly the right amount of subdivision is used depending on
the distance of the object to the camera.

For baked displacement maps, best results are achieved with 16 or 32-bit float maps,
as 8-bit images often can not represent all the necessary detail.

**See also**
The [Displace Modifier](../../../modeling/modifiers/deform/displace.md) can also be used to displace a mesh.

**Note**
Cycles does not support unique displacement per instance.

## Displacement and Bump

Section anchor. ^rst-add779838d291676

Both methods can be combined to use actual displacement for the bigger displacement and
bump for the finer details. This can provide a good balance to reduce memory usage.

Once you subdivide the mesh very finely, it is better to use only actual displacement in Cycles.
Keeping bump maps will then only increase memory usage and slow down renders.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/materials/components/displacement.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/materials/components/displacement.html)
