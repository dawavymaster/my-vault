---
title: "Specular BSDF"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/shader_nodes/shader/specular_bsdf.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/shader/specular_bsdf.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/shader/specular_bsdf.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.ShaderNodeEeveeSpecular`. ^rst-916cd0c60ac3a119

# Specular BSDF

Section anchor. ^rst-4eeda69583552ea3

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_ShaderNodeEeveeSpecular.webp).
> Figure option: :align: right
> Figure option: :alt: Specular BSDF node.
**EEVEE Only**

The *Specular* BSDF (Bidirectional Scattering Distribution Function)
combines multiple layers into a single easy to use node.

It is similar to the [Principled BSDF](principled.md) node
but uses the *specular* workflow instead of the metallic.
It has far fewer parameters and supports less features. Both might be merged into one node in the future.

The specular workflow functions by specifying the facing (along normal) reflection color.
The result may not be physically plausible because there is no energy conservation.

## Inputs

Section anchor. ^rst-da0f922a9edd5595

**Base Color**
Diffuse surface color. For conductor materials (metals) it should be black.

**Specular**
Amount of specular reflection. Specifies facing (along normal)
reflectivity. Conductor materials (metals) can have colored specular reflection.

**Hint**
To compute this value for a realistic material with a known index of
refraction, you may use this special case of the Fresnel formula:
$specular = ((ior - 1)/(ior + 1))^2$

For example:

- water: ior = 1.33, specular = 0.02
- glass: ior = 1.5, specular = 0.04
- diamond: ior = 2.417, specular = 0.17

**Roughness**
Specifies microfacet roughness of the surface for diffuse and specular reflection.

**Hint**
When converting from the older *Glossy BSDF* node, use the square root of the original value.

**Emissive Color**
Color of the emitted light. This light is added to the BSDF result.

**Transparency**
Transparency factor. This is the inverse of the alpha channel (1 - alpha) you find in an image.
Use an Invert node to convert alpha to transparency.
This will only have an effect if the material uses a blend mode other than opaque.

**Normal**
Controls the normals of the base layers.

**Clear Coat**
Extra white specular layer on top of others.
This is useful for materials like car paint and the like.

**Clear Coat Roughness:**
Roughness of clear coat specular.

**Clear Coat Normal**
Controls the normals of the *Clear Coat* layer.

**Ambient Occlusion**
Amount of occlusion to apply to indirect lighting. Usually a bake ambient occlusion map.
The final occlusion factor is the minimum of this input and the runtime ambient occlusion effect.

## Properties

Section anchor. ^rst-feff926782f588e5

This node has no properties.

## Outputs

Section anchor. ^rst-2d0dac11f1bea76d

**BSDF**
Standard shader output.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/shader/specular_bsdf.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/shader_nodes/shader/specular_bsdf.html)
