---
title: "Principled Volume"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/shader_nodes/shader/volume_principled.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/shader/volume_principled.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/shader/volume_principled.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.ShaderNodeVolumePrincipled`. ^rst-66308a6681ea719e

# Principled Volume

Section anchor. ^rst-436468872370f98f

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_ShaderNodeVolumePrincipled.webp).
> Figure option: :align: right
> Figure option: :alt: Principled Volume node.
The *Principled Volume* shader combines all volume shading components into
a single easy to use node. Volumes like smoke and fire can be rendered with
a single shader node, which includes scattering, absorption and blackbody emission.

## Inputs

Section anchor. ^rst-063e38d98d6ffe50

**Color**
Volume scattering color.
**Color Attribute**
Volume grid for coloring the volume. Use "color" for smoke simulations.
**Density**
Density of the volume.
**Density Attribute**
Volume grid to define the density, typically "density".
**Anisotropy**
Backward or forward scattering direction.
**Absorption Color**
Volume shadow color tint.
**Emission Strength**
Amount of light to emit.
**Emission Color**
Emission color tint.
**Blackbody Intensity**
Blackbody emission for fire. Set to 1 for physically accurate intensity.
**Blackbody Tint**
Color tint for blackbody emission.
**Temperature**
Temperature in kelvin for blackbody emission, higher values emit more.
**Temperature Attribute**
Volume grid to define the temperature, typically "temperature".

## Properties

Section anchor. ^rst-8e4dac70df97ff64

This node has no properties.

## Outputs

Section anchor. ^rst-2a97b16e1a7dd610

**Volume**
The Volume Shader output must be plugged into the *Volume Input*
of the [Material](../output/material.md)
or [World](../output/world.md) Output node.

## Examples

Section anchor. ^rst-1e8b49383141e733

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_materials_components_volume_principled.jpg).

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/shader/volume_principled.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/shader_nodes/shader/volume_principled.html)
