---
title: "Volume Scatter"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/shader_nodes/shader/volume_scatter.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/shader/volume_scatter.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/shader/volume_scatter.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.ShaderNodeVolumeScatter`. ^rst-367f2f8c4fc2b43a

# Volume Scatter

Section anchor. ^rst-4e2d2bb80770526a

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_ShaderNodeVolumeScatter.png).
> Figure option: :align: right
> Figure option: :alt: Volume Scatter node.
The *Volume Scatter* node allows light to be scattered as it passes through the volume.
Typical usage would be to add fog to a scene. It can also be used with
the [Volume Absorption](volume_absorption.md) node to create smoke.

## Inputs

Section anchor. ^rst-063e38d98d6ffe50

**Color**
Scattering coefficients per color channel.
**Density**
The density of the scatter effect.
**Anisotropy **Henyey-Greenstein** **Draine****
Controls the relative amount of backward and forward scattering.
**IOR **Fournier-Forand****
Refractive index of the scattering particles relative to water. Common ocean waters range between
1.0 and 1.2, while turbid waters with higher density of particles have higher IORs.
**Backscatter **Fournier-Forand****
Fraction of light that is scattered backwards. Most oceanic particles have backscatter
values between 0.001 (e.g., very large phytoplankton) and 0.1 (e.g., very small mineral particles),
pure water has a backscatter of 0.5. Values taken from
[Ocean Optics Web Book ](https://www.oceanopticsbook.info/view/scattering/the-fournier-forand-phase-function).
**Alpha **Draine****
Blending factor between Henyey-Greenstein ($\alpha = 0$)
and Cornette & Shanks ($\alpha = 1$) phase functions.
**Diameter **Mie****
Diameter of the scattering particles in µm.

## Properties

Section anchor. ^rst-c3923c1d988caced

Reference anchor: `bpy.types.ShaderNodeVolumeScatter.phase`. ^rst-cf9e7ab754542ecd

**Phase**
Volume scattering phase function.

**:Henyey-Greenstein:**
Simple and widely used phase function, useful for approximating scattering in biological tissues.
**:Fournier-Forand:**
**Cycles Only**
Suitable for modeling the scattering of light in underwater environments.
**:Draine:**
**Cycles Only**
Suitable for modeling the scattering of interstellar dust.
**:Rayleigh:**
**Cycles Only**
Describes the scattering by particles with a size smaller than the wavelength of light,
such as the scattering of sunlight in earth's atmosphere.
**:Mie:**
**Cycles Only**
Describes the scattering by particles with a size larger than the wavelength of light, such as cloud and fog.

**Tip**
These phase functions can be combined using a [Mix Shader](mix.md).

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_shader_volume-scatter_phase.svg).
> Figure option: :align: center
> Figure option: :alt: Volume Scattering Function in logarithmic scale.
Volume scattering phase as a function of angles between the incoming and the outgoing direction,
in logarithmic scale. Light comes from the left side.

## Outputs

Section anchor. ^rst-18813ec3937860bf

**Volume**
The Volume Shader output must be plugged into the *Volume Input*
of the [Material](../output/material.md)
or [World](../output/world.md) Output node.

## Examples

Section anchor. ^rst-41497afaacf5c158

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_shader_volume-scatter_example.png).
Example of Volume Scatter.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/shader/volume_scatter.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/shader_nodes/shader/volume_scatter.html)
