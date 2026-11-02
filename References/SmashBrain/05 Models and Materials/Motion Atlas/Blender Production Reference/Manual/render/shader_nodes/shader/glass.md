---
title: "Glass BSDF"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/shader_nodes/shader/glass.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/shader/glass.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/shader/glass.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.ShaderNodeBsdfGlass`. ^rst-1d93a953efe50ac1

# Glass BSDF

Section anchor. ^rst-033dceaa265cd004

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_ShaderNodeBsdfGlass.webp).
> Figure option: :align: right
> Figure option: :alt: Glass BSDF node.
The *Glass* BSDF (Bidirectional Scattering Distribution Function)
is used to add a Glass-like shader mixing refraction and reflection at grazing angles.
Like the transparent shader, only pure white will make it transparent.
The glass shader tends to cause noise due to caustics.
Since the Cycles path tracing integrator is not very good at rendering caustics,
it helps to combine this with a transparent shader for shadows;
for [more details see here](../../cycles/optimizations/reducing_noise.md#^rst-eb9bca36ea433a70).

## Inputs

Section anchor. ^rst-5a5f0c955a473853

**Color**
Color of the surface, or physically speaking, the probability that light is transmitted for each wavelength.
**Roughness**
Influences sharpness of the refraction; perfectly sharp at 0.0 and smoother with higher values.
**Anisotropy **Cycles Only****
Controls the amount the reflection and refraction stretch along the surface of the material.
A value of 0.0 means isotropic.
Higher values give elongated highlights orthogonal to the tangent direction;
negative values give highlights shaped along the tangent direction.
**Rotation **Cycles Only****
Rotation of the anisotropic tangent direction.
Value 0.0 equals 0° rotation, 0.25 equals 90° and 1.0 equals 360° = 0°.
This can be used to texture the tangent direction.
**IOR**
Index of refraction ([IOR](../../../glossary/index.md#^rst-9fb0504520ef2f91)) defining how much the ray changes direction. At 1.0
rays pass straight through like transparent; higher values give more refraction.
**Normal**
Normal used for shading; if nothing is connected the default shading normal is used.
**Tangent**
Tangent used for shading; if nothing is connected the default shading tangent is used.

### Thin Film **Cycles Only**

Section anchor. ^rst-a734bb82c58b27b2

Thin Film simulates the effect of interference in a thin film sitting on top of the material.
This causes the specular reflection to be colored in a way which strongly depends on the view
angle as well as the film thickness and the index of refraction ([IOR](../../../glossary/index.md#^rst-9fb0504520ef2f91)) of the film and
the material itself.

This effect is commonly seen on e.g. oil films, soap bubbles or glass coatings. While its
influence is more obvious in specular highlights, it also affects transmission.

**Thickness**
The thickness of the film in nanometers. A value of 0 disables the simulation.
The interference effect is strongest between roughly 100 and 1000 nanometers, since this is
near the wavelengths of visible light.
**IOR**
Index of refraction ([IOR](../../../glossary/index.md#^rst-9fb0504520ef2f91)) of the thin film.
The common range for this value is between 1.0 (vacuum and air) and roughly 2.0,
though some materials can reach higher values.
The default value of 1.33 is a good approximation for water.
Note that when the value is set to 1.0 or to the main IOR of the material, the thin film
effect disappears since the film optically blends into the air or the material.

## Properties

Section anchor. ^rst-a435869b365d898c

**Distribution**
Microfacet distribution to use.

- :GGX: GGX microfacet distribution.
**:Multiscatter GGX:**
Takes multiple scattering events between microfacets into account.
This gives more energy conserving results, which would otherwise be visible as excessive darkening.
- :Beckmann: **Cycles Only**
Beckmann microfacet distribution.

## Outputs

Section anchor. ^rst-12c5ba65e32b6a7e

**BSDF**
Standard shader output.

## Examples

Section anchor. ^rst-1289b9fe6cd2e258

**Table — structured rows**
Table option: :widths: auto
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_shader_glass_example.jpg).
Sharp Glass example.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_shader_glass_behavior-sharp.svg).
> Figure option: :width: 308px
Sharp Glass behavior.

**Row 2**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_shader_glass_example-rough.jpg).
Rough Glass example.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_shader_glass_behavior.svg).
> Figure option: :width: 308px
Rough Glass behavior.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/shader/glass.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/shader_nodes/shader/glass.html)
