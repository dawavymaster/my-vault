---
title: "Fresnel Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/shader_nodes/input/fresnel.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/input/fresnel.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/input/fresnel.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.ShaderNodeFresnel`. ^rst-21e119dbea4ce465

# Fresnel Node

Section anchor. ^rst-023b07ddd5aa2287

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_ShaderNodeFresnel.webp).
> Figure option: :align: right
> Figure option: :alt: Fresnel Node.
The *Fresnel* (or *Dielectric Fresnel*) node computes the proportion of light reflected
off a surface at a given viewing angle, based on the index of refraction ([IOR](../../../glossary/index.md#^rst-9fb0504520ef2f91)).
At grazing angles, more light is reflected than at a direct view —
matching real-world behavior where windows and water appear more reflective at the edges.
The output weight ranges from 0.0 to 1.0 and is used as a blend factor in a *Mix Shader* node.

This node provides a direct IOR input, which determines the strength of the Fresnel effect.
For cases where adjusting the IOR is not critical or where a simpler 0.0–1.0 value range is preferred,
consider the *Fresnel* output of the [Layer Weight Node](layer_weight.md),
which maps a *Blend* value of 0.5 to an IOR of 1.5 and offers a more convenient input range.

The most common use is mixing between two shaders — for example, a glossy refraction shader
and a glossy reflection shader to create glass, or a diffuse base shader and a glossy coating
shader to create plastic. At grazing angles the glossy coating or reflection dominates;
straight-on, the diffuse base or refraction shows through.

## Inputs

Section anchor. ^rst-d333af2103d4d175

**IOR**
Index of refraction ([IOR](../../../glossary/index.md#^rst-9fb0504520ef2f91)) of the material. Controls how strong the Fresnel
effect appears. Common IOR values:

  - 1.00 : Air
  - 1.33 : Water
  - 1.50 : Typical glass / standard plastic
  - 1.52 : Window glass (float glass)
  - 1.77 : Sapphire
  - 2.42 : Diamond

Higher values produce stronger reflection at edges.
Lower values make the reflection visible over a wider range of viewing angles.
**Normal**
Optional input for a bump or normal map. When connected, the surface angle
at each point is modified by the bump/normal detail before computing the Fresnel weight.
This makes the reflection pattern respond to surface texture, adding realism
to materials with visible surface detail.

## Properties

Section anchor. ^rst-aeeda93eecf3a99b

This node has no properties.

## Outputs

Section anchor. ^rst-7bb5cd4d1df8b1e3

**Factor**
Fresnel weight in the range 0.0 to 1.0. At normal incidence (head-on view)
the output reaches its minimum; at grazing angles it reaches 1.0 (maximum reflection).
For a typical IOR of 1.5, the minimum value at normal incidence is approximately 0.04,
corresponding to the ~4% reflection that even glass has when viewed straight-on.
Use this as the *Fac* input of a *Mix Shader* node to blend between two shaders.

## Examples

Section anchor. ^rst-980211215b8affa5

### Glass Material (Refraction + Reflection)

Section anchor. ^rst-442959d08798b35e

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_input_fresnel_example-glass.png).
Glass material: the checkerboard floor is visible through the center (refraction),
while the edges show strong reflection.

A classic glass setup using the Fresnel node:

- Connect the *Fresnel* node's *Factor* to the *Fac* of a *Mix Shader* node.
- Connect a *Glossy BSDF* (with roughness near 0.0) to the first shader input (refraction).
- Connect a second *Glossy BSDF* (also low roughness) to the second shader input (reflection).
- Set *IOR* to 1.5 for typical glass. At grazing angles, the reflection dominates;
looking straight through, the refraction shows.
- Note: in modern Blender, a *Glass BSDF* or *Principled BSDF* with *Transmission*
handles glass more conveniently. This manual setup is shown to illustrate
how Fresnel-driven mixing works and can be applied to custom effects.

### Plastic with Glossy Coating

Section anchor. ^rst-6f69556fe2dea6e0

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_input_fresnel_example-plastic.png).
Plastic material: the diffuse base color shows straight-on, while the glossy
coating reflects the environment at the edges.

Create plastic or clear-coated materials by mixing a diffuse base with a glossy top layer:

- Connect the *Factor* output to the *Fac* of a *Mix Shader* node.
- Connect a *Diffuse BSDF* to the first shader input (the base material).
- Connect a *Glossy BSDF* to the second shader input (the coating).
- Set *IOR* to 1.5 for standard plastic. At edges, the glossy coating reflects the environment;
straight-on, the diffuse color shows through.
- Adjust the *Glossy BSDF* roughness to control the sharpness of reflections.

### Environment Map Reflection

Section anchor. ^rst-6a2c1a59995bbe7e

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_input_fresnel_example-environment.png).
Environment map reflection: the checker pattern of the environment texture is
reflected at the edges of the sphere, while the center stays diffuse.

Use the Fresnel weight to control the strength of an environment map:

- Connect the *Factor* output to the *Fac* of a *Mix Shader* node.
- Connect a *Diffuse BSDF* to the first shader input.
- Connect a *Glossy BSDF* (with low roughness) to the second shader input,
with an *Environment Texture* driving its color.
- For a simple non-physical glow, an *Emission* shader can also be used.
- Lower the *IOR* (e.g. 0.9) to widen the reflective band and make the
environment map more prominent across the surface.
- At edges, the environment is strongly visible, simulating a reflective coating.
- This creates a non-destructive way to add edge reflections without altering
the base material.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/input/fresnel.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/shader_nodes/input/fresnel.html)
