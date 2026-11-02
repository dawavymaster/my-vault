---
title: "Displacement Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/shader_nodes/displacement/displacement.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/displacement/displacement.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/displacement/displacement.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.ShaderNodeDisplacement`. ^rst-41fd942b1a7e2c6f

# Displacement Node

Section anchor. ^rst-718d5e61677dfcf4

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_ShaderNodeDisplacement.webp).
> Figure option: :align: right
> Figure option: :alt: Displacement Node.
The *Displacement* node is used to displace the surface along the surface normal,
to add more detail to the geometry. Both procedural textures and baked displacement maps
can be used.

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

Section anchor. ^rst-84f809ce266185ae

**Height**
Distance to displace the surface along the normal.
This is where a texture node can be connected.
**Midlevel**
Neutral displacement value that causes no displacement.
With the default 0.5, any lower values will cause the surfaces to be pushed inwards,
and any higher values will push them outwards.
**Scale**
Increase or decrease the amount of displacement.
**Normal**
Standard normal input.

## Properties

Section anchor. ^rst-92d55eba732acce3

**Space**
Object Space means the displacement scales along with the object.
When using World Space the object scale is ignored.

## Outputs

Section anchor. ^rst-bae3ef215bca495b

**Displacement**
Displacement offset to be connected into the Material Output.

## Examples

Section anchor. ^rst-36e50da919b2f33d

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_materials_components_displacement_node-setup.png).
Typical displacement node setup.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_materials_components_displacement_example.jpg).
Bump only, displacement only, and displacement and bump combined.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/displacement/displacement.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/shader_nodes/displacement/displacement.html)
