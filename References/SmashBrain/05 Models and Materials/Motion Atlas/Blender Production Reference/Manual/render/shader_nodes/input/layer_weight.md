---
title: "Layer Weight Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/shader_nodes/input/layer_weight.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/input/layer_weight.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/input/layer_weight.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.ShaderNodeLayerWeight`. ^rst-5cf5acf8b0761a22

# Layer Weight Node

Section anchor. ^rst-585815af03da0102

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_ShaderNodeLayerWeight.webp).
> Figure option: :align: right
> Figure option: :alt: Layer Weight Node.
The *Layer Weight* node outputs weight values used for blending between two shaders
via the *Mix Shader* node. It provides two types of angle-dependent weights that control
how much of each shader is visible at different viewing angles.

It is most commonly used to create realistic materials where the surface appearance
changes depending on whether you are looking at it head-on or at a glancing angle —
such as a glossy coating over a rough base, or edge highlights on a diffuse surface.

## Inputs

Section anchor. ^rst-5a5f0c955a473853

**Blend**
Controls the spread and sharpness of the transition. The default value of
0.5 is a good starting point. Higher values sharpen the edge, lower values
produce a wider, more gradual blend.
For the *Fresnel* output, *Blend* maps to the index of refraction:
0.5 corresponds to IOR 1.5 (glass/plastic), lower values approximate lower
IOR (weaker reflection), higher values produce stronger, mirror-like reflection.
**Normal**
Optional input for a bump or normal map. When connected, the surface angle
at each point is modified by the bump/normal detail before computing the weight.
This makes the weight respond to surface texture — raised areas and depressions
produce different blending values, adding realism to layered materials.

## Properties

Section anchor. ^rst-532d9d798f62bf99

This node has no properties.

## Outputs

Section anchor. ^rst-e4268064b94d3d13

**Fresnel**
Dielectric Fresnel weight in the range 0.0 to 1.0. At 0.0 the surface is
viewed head-on (no Fresnel effect); at 1.0 the surface is at a grazing angle
(maximum reflection). Use this as the *Fac* input of a *Mix Shader* node.

Common use: mix a diffuse base shader with a glossy coating shader
to create plastic or clear-coated materials.

**Facing**
Geometric angle weight in the range 0.0 to 1.0. Outputs 1.0 when the surface
directly faces the viewer, and 0.0 when viewed at a grazing angle.
Unlike *Fresnel*, this output is not affected by the index of refraction —
it is purely based on surface orientation.

Common use: create edge glow or rim light effects by placing an *Emission*
shader in the first slot of a *Mix Shader* node (since Fac = 0 at edges
shows the first shader), with a diffuse surface in the second slot.

**Tip**
Use *Fresnel* when you need physically accurate reflection (plastic, glass, coated).
Use *Facing* for artistic control or when IOR-based behavior is not desired.

## Examples

Section anchor. ^rst-6f29f085c21199f2

### Glossy Coating over Diffuse (Fresnel)

Section anchor. ^rst-88f5dad8cad3ee43

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_input_layer-weight_example-coating.png).
Glossy coating over a diffuse base: the *Diffuse BSDF* shows through the center
while the *Glossy BSDF* dominates the edges.

A classic setup for plastic or clear-coated materials:

- Connect the *Fresnel* output to the *Fac* input of a *Mix Shader* node.
- Connect a *Diffuse BSDF* to the first shader input (the base).
- Connect a *Glossy BSDF* to the second shader input (the coating).
- Adjust *Blend* to control how strong the reflection appears at edges.
- At grazing angles, the glossy coating dominates; straight-on, the diffuse base shows through.

### Edge Glow with Emission (Facing)

Section anchor. ^rst-61b3707127538c4f

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_input_layer-weight_example-edge-glow.png).
Edge glow effect: the *Diffuse BSDF* is visible at the center while the *Emission*
shader creates a bright rim light at the edges.

Since *Facing* outputs 1.0 at the center and 0.0 at edges,
place the emission in the first shader slot of the *Mix Shader* node:

- Connect the *Facing* output to the *Fac* input of a *Mix Shader* node.
- Connect an *Emission* shader to the first shader input.
- Connect a *Diffuse BSDF* (or *Principled BSDF*) to the second shader input.
- At the center (Fac ≈ 1.0), the second shader (diffuse) dominates.
- At the edges (Fac ≈ 0.0), the first shader (emission) dominates,
creating a rim light effect.

Alternatively, use the *Fresnel* output for a more intuitive setup:
connect *Diffuse* to the first slot, *Emission* to the second slot —
*Fresnel* naturally puts the weight at the edges.
Adjust *Blend* to control the width of the glow band.

### Bump/Normal Map Interaction

Section anchor. ^rst-e3afdf258233db0f

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_input_layer-weight_example-bump.png).
Connecting a *Bump* node to the *Normal* input of *Layer Weight* makes the
Fresnel/Facing weight respond to surface texture. The reflection becomes
irregular, following the bumps and depressions instead of a smooth gradient.

To make the weight respond to surface texture:

- Connect a *Noise Texture* to a *Bump* node.
- Connect the *Bump* node output to the *Normal* input of the *Layer Weight* node.
- Now the *Fresnel* (or *Facing*) weight varies across the bumps —
raised areas and depressions produce different mixing values,
giving the material surface a more realistic, detailed appearance.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/input/layer_weight.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/shader_nodes/input/layer_weight.html)
