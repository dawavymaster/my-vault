---
title: "World Output Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/shader_nodes/output/world.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/output/world.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/output/world.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.ShaderNodeOutputWorld`. ^rst-31e99e138dff7827

# World Output Node

Section anchor. ^rst-0f40eff26820bde6

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_ShaderNodeOutputWorld.webp).
> Figure option: :align: right
> Figure option: :alt: World Node.
The *World Output* node is used to output color information to the scene's
[World](../../lights/world.md).

To access this node, change the *Shader Type* in the header of
the Shader Editor to *World*.

## Inputs

Section anchor. ^rst-b5966dcc54711a53

**Surface**
The appearance of the environment.
Usually connected to a [Background](../shader/background.md) shader.
**Volume**
Used to add volumetric effects to the world.
See the shaders [Principled Volume](../shader/volume_principled.md),
[Volume Absorption](../shader/volume_absorption.md),
and [Volume Scatter](../shader/volume_scatter.md) for more information.

**Note**
It's not possible to have a Surface and a Volume at the same time: surfaces are assumed to be
at an infinite distance from the camera, so they will always be fully occluded by the volume.

## Properties

Section anchor. ^rst-62515b96f5614a0d

**Target**
Render engine the input shaders are used for.
By default, shaders are shared between Cycles and EEVEE --
with multiple output nodes, a specialized shader setup can be created for each.

## Outputs

Section anchor. ^rst-1883225af93a1162

This node has no outputs.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/output/world.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/shader_nodes/output/world.html)
