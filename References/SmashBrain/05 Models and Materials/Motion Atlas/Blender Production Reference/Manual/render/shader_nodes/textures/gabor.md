---
title: "Gabor Texture Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/shader_nodes/textures/gabor.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/textures/gabor.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/textures/gabor.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.ShaderNodeTexGabor`. ^rst-476339cc6b1ebc99

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/textures/gabor.rst#L2).

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/textures/gabor.rst#L3).

# Gabor Texture Node

Section anchor. ^rst-2482989a3f387edf

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_ShaderNodeTexGabor.webp).
> Figure option: :align: right
> Figure option: :alt: Gabor Texture Node.
The *Gabor Texture* node evaluates a Gabor noise at the input texture coordinates. Gabor noise is
visually characterized by random interleaved bands whose direction and width can be controlled.
Additionally, it can be used to create omnidirectional noise like the standard Noise Texture node,
but since it is more expensive to compute, using the Noise Texture node is probably the better
option in those cases. See the examples for more information.

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/textures/gabor.rst#L20).

## Inputs

Section anchor. ^rst-45e3479462aab11c

**Vector**
The coordinates at which Gabor noise will be evaluated. The Z component is ignored in the 2D
case. Defaults to *Generated* texture coordinates if the socket is left unconnected.
**Scale**
Scale of the Gabor noise.
**Frequency**
The rate at which the Gabor noise changes across space. This is different from the Scale input
in that it only scales perpendicular to the Gabor noise direction.
**Anisotropy**
The directionality of Gabor noise. 1 means the noise is completely directional, while 0 means
the noise is omnidirectional.
**Orientation**
The direction of anisotropic Gabor noise. This is an angle for the 2D case, while it is a unit
direction vector for the 3D case.

## Properties

Section anchor. ^rst-8e55d1832ac1644c

**Type**
Type of Gabor noise texture.

**:2D:**
Evaluates the noise in 2D space. The Z component of the input vector is ignored.
**:3D:**
Evaluates the noise in 3D space.

**Note**
Higher dimensions corresponds to higher render time, so lower dimensions should be used
unless higher dimensions are necessary.

## Outputs

Section anchor. ^rst-1fbbc8b2726be195

**Value**
The Gabor noise value with both random intensity and phase. This is equal to sine the phase
multiplied by the intensity.
**Phase**
The phase of the Gabor noise, which has no random intensity.
**Intensity**
The intensity of the Gabor noise, which has no random phase.

## Examples

Section anchor. ^rst-6f29f085c21199f2

The following table demonstrates different outputs of the node with different parameters. As can be
seen, the noise is visually characterized by interleaved bands that are generally oriented in a
specific direction. But the *Anisotropy* parameter can be decreased below 1 to make the bands more
random in directions. The *Frequency* parameter determines the number of bands perpendicular to the
direction of the noise. However, the *Scale* parameter can also be used to globally increase the
number of bands, so consider increasing the scale first since high frequency noise can suffer from
low contrast and limited interleaving of bands.

**Table: Different outputs with different parameters. — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_textures_gabor_example-value.jpg).
> Figure option: :width: 320px
Value output. Frequency = 2. Anisotropy = 1.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_textures_gabor_example-phase.jpg).
> Figure option: :width: 320px
Phase output. Frequency = 2. Anisotropy = 1.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_textures_gabor_example-intensity.jpg).
> Figure option: :width: 320px
Intensity output. Frequency = 2. Anisotropy = 1.

**Row 2**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_textures_gabor_example-value-high-frequency.jpg).
> Figure option: :width: 320px
Value output. Frequency = 3. Anisotropy = 1.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_textures_gabor_example-phase-high-frequency.jpg).
> Figure option: :width: 320px
Phase output. Frequency = 3. Anisotropy = 1.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_textures_gabor_example-intensity-high-frequency.jpg).
> Figure option: :width: 320px
Intensity output. Frequency = 3. Anisotropy = 1.

**Row 3**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_textures_gabor_example-value-isotropic.jpg).
> Figure option: :width: 320px
Value output. Frequency = 2. Anisotropy = 0.7.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_textures_gabor_example-phase-isotropic.jpg).
> Figure option: :width: 320px
Phase output. Frequency = 2. Anisotropy = 0.7.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_textures_gabor_example-intensity-isotropic.jpg).
> Figure option: :width: 320px
Intensity output. Frequency = 2. Anisotropy = 0.7.

Gabor noise is decomposed into a *Phase* and an *Intensity* components, where the Gabor value is
computed as sine the phase multiplied by the intensity, noting that the phase output is normalized
to the [0, 1] range.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_textures_gabor_example-value-from-phase-intensity.png).
Compute the value output from the phase and intensity outputs.

The advantage of the *Phase* output is that it has no random intensities and no low contrast areas
as in the value output, so it can be used as a base for textures that are more structured in nature,
like sand dunes.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_textures_gabor_example-sand.png).
Sand dune-like structures creates using the phase output.

The main advantage and use of the *Intensity* output is that it provides information about the
location of *singularities* in the *Phase* output. Singularities are those areas in the phase where
the bands meet, which are shown in red in the following figure. Those areas will be close to zero in
the *Intensity* output. So if those areas are undesirable, they can be hidden by multiplying by a
variant of the *Intensity* output.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_textures_gabor_example-singularities.png).
Visualization of the areas where singularities happen.

Inputs can be varies across space to get more interesting patterns.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_textures_gabor_example-variable-inputs.png).
Varying the frequency and orientation across space.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/textures/gabor.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/shader_nodes/textures/gabor.html)
