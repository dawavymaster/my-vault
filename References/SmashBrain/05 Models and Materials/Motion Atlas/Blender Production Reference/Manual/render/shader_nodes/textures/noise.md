---
title: "Noise Texture Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/shader_nodes/textures/noise.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/textures/noise.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/textures/noise.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.ShaderNodeTexNoise`. ^rst-2f6e80ea4c58a7bc

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/textures/noise.rst#L2).

# Noise Texture Node

Section anchor. ^rst-ca8a4ac7ba00ec2c

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_ShaderNodeTexNoise.webp).
> Figure option: :align: right
> Figure option: :alt: Noise Texture Node.
The *Noise Texture* node evaluates a fractal Perlin noise at the input texture coordinates.
It can be used for a single Perlin noise evaluation, or for combining multiple octaves
(layers) with increasingly finer detail.

## Inputs

Section anchor. ^rst-b5966dcc54711a53

The inputs are dynamic: they become available if needed depending on the node properties.

**Vector**
Texture coordinate to evaluate the noise at;
defaults to *Generated* texture coordinates if the socket is left unconnected.
**W**
Texture coordinate to evaluate the noise at.
**Scale**
Scale of the base noise octave.
**Detail**
Number of noise octaves. This can have a fractional part, in which case a blend
is performed (e.g. a Detail of 2.5 results in a 50% blend between 2 and 3 octaves).
**Roughness**
Blend between a smoother noise pattern, and rougher with sharper peaks.
**Lacunarity**
The difference between the scale of each two consecutive octaves.
Larger values corresponds to larger scale for higher octaves.
**Offset**
An added offset to each octave, determines the level where the highest octave will appear.
**Gain**
An extra multiplier to tune the magnitude of octaves.
**Distortion**
Amount of distortion.

## Properties

Section anchor. ^rst-8e4dac70df97ff64

**Dimensions**
The dimensions of the space to evaluate the noise in.

:1D: Evaluate the noise in 1D space at the input *W*.
:2D: Evaluate the noise in 2D space at the input *Vector*. The Z component is ignored.
:3D: Evaluate the noise in 3D space at the input *Vector*.
:4D: Evaluate the noise in 4D space at the input *Vector* and the input *W* as the fourth dimension.

**Note**
Higher dimensions corresponds to higher render time,
so lower dimensions should be used unless higher dimensions are necessary.

**Type**
Type of Noise texture, with different ways to combine octaves.

**:fBM:**
Fractal Brownian motion, produces a homogeneous and isotropic result.
Values from octaves are added together.
**:Multifractal:**
More uneven, varying by location similar to real terrain.
Values from octaves are multiplied together.
**:Hybrid Multifractal:**
Creates peaks and valleys with different roughness values, like real mountains rise out of flat plains.
Combines octaves using both addition and multiplication.
**:Ridged Multifractal:**
Creates sharp peaks. Calculates the absolute value of the noise,
creating "canyons", and then flips the surface upside down.
**:Hetero Terrain:**
Similar to *Hybrid Multifractal* creates a heterogeneous terrain, but with the likeness of river channels.

**Normalize **fBM****
If enabled, ensures that the output values stay in the range 0.0 to 1.0.
If disabled, the range is at most -(*Detail* + 1) to *Detail* + 1 (smaller if *Roughness* < 1).

## Outputs

Section anchor. ^rst-b3a318598d251d04

**Factor**
Value of fractal noise.
**Color**
Color with different fractal noise in each component.

## Examples

Section anchor. ^rst-2718195a9ae2f61c

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_textures_noise_example.jpg).
Noise Texture with high detail.

**Table: Different Noise types with the same parameters. — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_textures_musgrave_example-type-fbm.jpg).
> Figure option: :width: 320px
fBM (fractal Brownian Motion).

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_textures_musgrave_example-type-multifractal.jpg).
> Figure option: :width: 320px
Multifractal.

**Row 2**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_textures_musgrave_example-type-hybrid.jpg).
> Figure option: :width: 320px
Hybrid Multifractal.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_textures_musgrave_example-type-terrain.jpg).
> Figure option: :width: 320px
Heterogeneous Terrain.

**Row 3**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_textures_musgrave_example-type-ridged.jpg).
> Figure option: :width: 320px
Ridged Multifractal.

**Column 2:**
> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/textures/noise.rst#L126).

## Notes

Section anchor. ^rst-8102d093175afa0b

While the noise is random in nature, it follows a certain pattern that might not evaluate to
random values in some configurations. For instance, consider the following configuration
where a grid of objects have a material that evaluates a noise texture at their locations.
One might expect the objects to have random values since they have different locations,
but this is not the case.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_textures_noise_issue-constant-value.png).
An example configuration where the noise evaluates to a constant value.

It seems all objects have a value of 0.5. To understand why this happens, let us
look at the following plot of a 1D noise texture.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_textures_noise_1d-noise-plot.png).
A plot of a 1D noise with zero details and zero distortion.

The horizontal line denotes a value of 0.5 and the vertical lines denotes whole numbers assuming
a noise scale of 1. As can be seen, the noise always intersects the 0.5 line at whole numbers.
Since the aforementioned objects were distributed on a grid and have whole number locations,
they all evaluate to 0.5. Which explains the issue at hand.

Generally, any discrete evaluation of noise at integer multiples of the reciprocal of
the noise scale will always evaluate to 0.5. It also follows that evaluations closer to
that will have values close to 0.5. In such cases, it is almost always preferred to use
the White Noise Texture.

Regardless, one can mitigate this issue in a number of ways:

- Adjust the scale of the noise to avoid aligning the noise with the evaluation domain.
- Add an arbitrary offset to the texture coordinates to break the alignment with the evaluation domain.
- Evaluate the noise at a higher dimension and adjust the extra dimension
until a satisfactory result is achieved.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_textures_noise_issue-constant-value.png).
Constant value issue.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_textures_noise_solution1-constant-value.png).
Mitigating the issue by adjusting the scale.

**Row 2**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_textures_noise_solution2-constant-value.png).
Mitigating the issue by adding an arbitrary offset.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_textures_noise_solution3-constant-value.png).
Mitigating the issue by evaluating at a higher dimension.

Similarly, in other configurations, one might experience some banding patterns in the noise,
where there are bands of high contrast areas followed by banding of low contrast areas.
For instance, planar surfaces that are slightly tilted along one of the axis
will have such a banding pattern.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_textures_noise_issue-banding.png).
An example configuration where the noise have a banding pattern.

This happens because the slight tilt along one of the axis causes values along
the perpendicular axis to change very slowly making the grid structure of
the noise more apparent. The easiest way to mitigate this issue to rotate
the coordinates by an arbitrary amount.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_textures_noise_solution-banding.png).
Mitigating the issue by rotating the coordinates by an arbitrary amount.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/textures/noise.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/shader_nodes/textures/noise.html)
