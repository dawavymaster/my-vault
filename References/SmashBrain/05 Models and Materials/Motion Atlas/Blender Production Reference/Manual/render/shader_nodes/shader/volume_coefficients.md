---
title: "Volume Coefficients"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/shader_nodes/shader/volume_coefficients.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/shader/volume_coefficients.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/shader/volume_coefficients.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.ShaderNodeVolumeCoefficients`. ^rst-8a7f2f4998f2c60e

# Volume Coefficients

Section anchor. ^rst-cec9912cb1667298

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_ShaderNodeVolumeCoefficients.png).
> Figure option: :align: right
> Figure option: :alt: Volume Coefficients node.
The *Volume Coefficients* node models three physical processes in a volume:
Absorption, Scattering and Emission, represented by their coefficients.
Typical usage is to plug in values from real-world measurements.

## Inputs

Section anchor. ^rst-063e38d98d6ffe50

### Absorption

Section anchor. ^rst-411d2663b4851c66

**Coefficients**
Probability density per color channel that light is absorbed per unit distance traveled in the medium.
It is equivalent to $(1-\text{Color}) \times \text{Density}$ in
[Volume Absorption](volume_absorption.md#^rst-4c78221c3fb5fffc).

### Scatter

Section anchor. ^rst-8b6cdeaf1408c294

**Coefficients**
Probability density per color channel of an out-scattering event occurring per unit distance traveled in the
medium. It is equivalent to $\text{Color} \times \text{Density}$ in
[Volume Scatter](volume_scatter.md#^rst-367f2f8c4fc2b43a).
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

**Note**
Above inputs are the same in [Volume Scatter](volume_scatter.md#^rst-367f2f8c4fc2b43a).

### Emission

Section anchor. ^rst-0807959e6dd47bd7

**Coefficients**
Emitted radiance per color channel that is added to a ray per unit distance.
It is equivalent to $\text{Color} \times \text{Strength}$ in [Emission](emission.md#^rst-a3d793eab1deb25a).

## Properties

Section anchor. ^rst-b6961a174de928a6

**Phase**
**Note: Same as [Phase](volume_scatter.md#^rst-cf9e7ab754542ecd) in Volume Scatter.**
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

## Outputs

Section anchor. ^rst-f4965a84aad8282d

**Volume**
The Volume Shader output must be plugged into the *Volume Input*
of the [Material](../output/material.md)
or [World](../output/world.md) Output node.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/shader/volume_coefficients.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/shader_nodes/shader/volume_coefficients.html)
