---
title: "Volume Absorption"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/shader_nodes/shader/volume_absorption.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/shader/volume_absorption.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/shader/volume_absorption.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.ShaderNodeVolumeAbsorption`. ^rst-4c78221c3fb5fffc

# Volume Absorption

Section anchor. ^rst-1254a436808e4078

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_ShaderNodeVolumeAbsorption.webp).
> Figure option: :align: right
> Figure option: :alt: Volume Absorption node.
The *Volume Absorption* node allows light to be absorbed as it passes through the volume.
Typical usage for this node would be water and colored glass.

## Inputs

Section anchor. ^rst-2ed1e4a9e04347c9

**Color**
Color of the volume.
**Density**
The density of the absorption effect.

## Properties

Section anchor. ^rst-709d0741c5c86e1e

This node has no properties.

## Outputs

Section anchor. ^rst-ca25c01d63546b2d

**Volume**
The Volume Shader output must be plugged into the *Volume Input*
of the [Material](../output/material.md)
or [World](../output/world.md) Output node.

## Examples

Section anchor. ^rst-8be0c11a02e12328

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_shader_volume-absorption_example.png).
Example of Volume Absorption.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/shader/volume_absorption.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/shader_nodes/shader/volume_absorption.html)
