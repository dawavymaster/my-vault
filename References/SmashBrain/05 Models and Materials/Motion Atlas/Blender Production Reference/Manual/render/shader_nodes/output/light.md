---
title: "Light Output Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/shader_nodes/output/light.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/output/light.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/output/light.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.ShaderNodeOutputLight`. ^rst-178fc8dcdfeed219

# Light Output Node

Section anchor. ^rst-616e85415bb0be18

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_ShaderNodeOutputLight.webp).
> Figure option: :align: right
> Figure option: :alt: Light Output node.
The *Light Output* node defines the final shader used by a
[Light object](../../lights/light_object.md).

It is used to control how a light emits energy in the scene using shader nodes.
Currently, light shaders are only supported by the Cycles render engine.
When evaluated in other contexts or renderers, the node has no effect.

See [cycles-light-nodes](../../cycles/light_settings.md#^rst-052e6ab68836c274) for more information about using shader nodes with lights.

## Inputs

Section anchor. ^rst-4625dd8b214bedbb

**Surface**
Shader defining the emitted light.
Typically this is an [Emission](../shader/emission.md) shader,
which controls the light's color and intensity.
Only emission-based shading affects lighting; other shader types have no effect
when connected to a light.

## Properties

Section anchor. ^rst-53407c235084421a

**Target**
Specifies which render engine the connected shader applies to.

- :All: The shader is used by all render engines.
- :Cycles: The shader is only used when rendering with Cycles.
- :EEVEE: The shader is only used when rendering with EEVEE.

Using multiple *Light Output* nodes with different targets allows creating
renderer-specific light setups.

## Outputs

Section anchor. ^rst-bf8c7535ad208cb9

This node has no outputs.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/output/light.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/shader_nodes/output/light.html)
