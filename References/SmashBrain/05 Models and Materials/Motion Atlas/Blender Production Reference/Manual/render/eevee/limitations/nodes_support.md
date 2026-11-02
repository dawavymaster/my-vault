---
title: "Supported Nodes"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/eevee/limitations/nodes_support.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/eevee/limitations/nodes_support.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/eevee/limitations/nodes_support.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Supported Nodes

Section anchor. ^rst-f836feb24a92f1d4

Most nodes are taken from Cycles. However, some features are missing and
may (or may not) be implemented in EEVEE in the future.

**See also**
[Shader Nodes](../../shader_nodes/index.md).
## EEVEE only Nodes

Section anchor. ^rst-2ca8b9ddfce9eeff

These nodes are only available if EEVEE is the active render engine. These nodes will not work in Cycles.

### Shader to RGB

Section anchor. ^rst-d02bc2a2c4bd4b0f

EEVEE supports the conversion of BSDF outputs into color inputs to make a wide variety of custom shading.
This is supported using the [Shader to RGB](../../shader_nodes/color/shader_to_rgb.md) node.
This node evaluates the lighting of the BSDFs connected to it similarly to a
*Blended* material and inherits its limitations.

Transparent BSDF is supported through the *Shader to RGB* workflow.
This allows access to the radiance behind an object, depending on the material type:

- **Dithered** material with *Raytraced Transmission* disabled will sample the nearest light probe.
- **Dithered** material with *Raytraced Transmission* enabled will show other
Dithered materials with transmission disabled, or fall back to the nearest probe.
- **Blended** material will show all Dithered materials, or fall back to the nearest probe.

### Specular BSDF

Section anchor. ^rst-53dee9fa64faaa37

This [node](../../shader_nodes/shader/specular_bsdf.md) implements the specular workflow
found in other render engines.

## Other Nodes Support

Section anchor. ^rst-5c773fb95537aa2f

If something is not listed here, it is supported.

### Shader Nodes

Section anchor. ^rst-eba2b74588ea4d6c

In the general case, shader nodes should behave more or less like in Cycles.
So be sure to check out the Cycles section of this manual for that.

**See also**
[Materials](../../shader_nodes/shader/index.md).
Although most BSDFs are supported, many of them are approximations and are not feature complete.

**Diffuse BSDF**
Roughness is not supported. Only Lambertian diffusion is supported.

**Glass / Refraction BSDF**
Only supports GGX and Multiscatter GGX distribution.
See [Raytracing limitations](limitations.md#^rst-dddbb13fa7126092).

**Glossy BSDF**
Only supports GGX and Multiscatter GGX distributions.

**Subsurface Scattering**
Random Walk sampling, IOR and Anisotropic are not supported.

**Transparent BSDF**
Colored and additive transparency are only compatible with blended modes.
When used with [Shader to RGB](../../shader_nodes/color/shader_to_rgb.md),
transparency can expose radiance behind objects depending on the material mode
and ray-traced transmission settings.

**Translucent BSDF**
Does not diffuse the light inside the object. It only lights the object with reversed normals.

**Principled BSDF**
Cumulative limitations from Diffuse BSDF, Glossy BSDF, Refraction BSDF and Subsurface Scattering.
Anisotropy is not supported. The Sheen layer is a crude approximation.

**Volume Absorption**
See [Volume Limitation](limitations.md#^rst-1b032546b050ecbe).

**Volume Scatter**
The anisotropy parameter will be mixed and averaged for all overlapping volumetric objects,
which is not physically correct and differs from Cycles.
Also see [Volume Limitation](limitations.md#^rst-1b032546b050ecbe).

**Principled Volume**
Same as Volume Scatter. See [Volume Limitation](limitations.md#^rst-1b032546b050ecbe).

**Holdout**
Partially supported, using dithered mode may give incorrect results.

**Anisotropic BSDF**
Not supported.

**Toon BSDF**
Not supported.

**Hair BSDF**
Not supported.

**Sheen BSDF**
Not supported.

**Principled Hair BSDF**
Not supported.

### Input Nodes

Section anchor. ^rst-8385a13a2738fe5c

**Ambient Occlusion**
The *Only Local* option is not supported.

**Geometry**
Pointiness is not supported.

**Random per Island**
Random per Island is not supported.

**Attribute**
Defaults to active UV layer. Only "density", "color", "flame" and "temperature" built-in Geometry attributes
are supported. UVs and Color Attributes are supported.
Only up to 8 Object or Instancer attributes per material (both types share the same limit), and 512 View Layer
attributes per scene are supported.

**Bevel**
Not supported.

**Curves Info**
The Random output uses a different RNG (Random Number Generator) algorithm.
Range and statistical distribution of the values should be the same but the values will be different.

**Light Path**
EEVEE has no real concept of rays. But in order to ease the workflow between Cycles and EEVEE
some of the outputs are only supported in particular cases.
This node makes it possible to tweak indirect lighting in the shader.

  - *Is Camera*: Supported.
  - *Is Shadow*: Supported.
  - *Is Diffuse*: Set to 1.0 when baking light probe volume. Otherwise is set to 0.0.
  - *Is Glossy*: Set to 1.0 when baking light probe sphere or plane. Otherwise is set to 0.0.
  - *Is Singular*: Not supported. Same as Is Glossy.
  - *Is Reflection*: Not supported. Same as Is Glossy.
  - *Is Transmission*: Not supported. Same as Is Glossy.
  - *Ray Length*: Not supported. Defaults to 1.0.
  - *Ray Depth*: Not supported. Defaults to 0.0.
  - *Diffuse Depth*: Partially supported. Set to 1.0 when baking light probe volume. Otherwise is set to 0.0.
  - *Glossy Depth*: Partially supported. Set to 1.0 when baking light probe sphere or plane. Otherwise is set to 0.0.
  - *Transparent Depth*: Not supported. Defaults to 0.
  - *Transmission Depth*: Not supported. Same as Glossy Depth.

**Note**
*Is Glossy* and *Is Camera* do not work with Screen Space Reflections/Refractions
but do work with reflection planes (whether used with SSR or not).

**Particle Info**
Not supported.

**Texture Coordinate**
*From Instancer* is not supported.

**UV Map**
*From Instancer* is not supported.

**Wireframe**
Pixel size option does not give exactly the same output as Cycles. The width can be a bit different.

### Texture Nodes

Section anchor. ^rst-128cbf81413ed355

Most texture nodes are supported except for the exceptions listed below:

**IES (Illuminating Engineering Society) Texture**
Not supported.

**Image Texture**
Smart Interpolation always uses Cubic interpolation.
Artifact present using Tube or Sphere projection with linear interpolation.
This is due to hardware mip-mapping and Anisotropic filtering.
This kind of artifact will be also visible if the texture coordinates provided are not continuous.
Using Box projection with *Extend type* set to Clip or Extend is not supported.
Instead, it will always use Repeat.

**Point Density**
Not supported.

### Other Nodes

Section anchor. ^rst-4e82afd3a06d9622

**Light Falloff**
Not supported.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/eevee/limitations/nodes_support.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/eevee/limitations/nodes_support.html)
