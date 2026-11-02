---
title: "White Noise Texture Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/shader_nodes/textures/white_noise.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/textures/white_noise.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/textures/white_noise.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.ShaderNodeTexWhiteNoise`. ^rst-206ec334346b2969

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/textures/white_noise.rst#L2).

# White Noise Texture Node

Section anchor. ^rst-9fc682a4cd940c0d

The *White Noise Texture* node returns a random number based on an input [Seed](../../../glossary/index.md#^rst-02891a3c4b9eeaf5).
The seed can be a number, a 2D vector, a 3D vector, or a 4D vector; depending on the *Dimensions* property.
The output number ranges between zero and one.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_ShaderNodeTexWhiteNoise.webp).
> Figure option: :align: right
> Figure option: :alt: White Noise Texture Node.
## Inputs

Section anchor. ^rst-b5966dcc54711a53

The inputs are dynamic, they become available if needed depending on the node properties.

**Vector**
Vector used as seed in 2D, 3D, and 4D dimensions.
**W**
Value used as seed in 1D and 4D dimensions.

## Properties

Section anchor. ^rst-80ddd3af6ce5dede

**Dimensions**
The dimensions of the space to evaluate the noise in.

:1D: The *W* input is used as seed.
:2D: The X and Y components of the *Vector* input are used as seed.
:3D: The *Vector* input is used as seed.
:4D: Both the *Vector* input and the *W* input are used as seed.

## Outputs

Section anchor. ^rst-e1c65d5e7fad5950

**Value**
Output random value.
**Color**
Output random color.

Reference anchor: `shader-white-noise-notes`. ^rst-a7640e855465ea13

## Notes

Section anchor. ^rst-65add0a61db0451e

### Precision

Section anchor. ^rst-2726bc58bc5d9ded

The slightest difference in seed values would result in completely different outputs.
Consequently, bad precision may have significant impact on the output.
Usually, we can mitigate this issue by:

- Eliminating the problematic seed value. If the problematic seed value is constant,
it should be eliminated by choosing a lower dimension or multiplying it by zero.
- Adding an arbitrary value to the seed. The issue might only happen at certain boundaries,
like unit boundaries, so simply adding an arbitrary value might solve the issue.
- Taking the absolute value of the seed. In computing, zero may be positive or negative,
so taking the absolute values unifies the zero into a single value.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_textures_white-noise_issue.png).
Precision issue due to signed zeros on the Z axis.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_textures_white-noise_solution1.png).
Mitigating the issue by eliminating the Z axis.

**Row 2**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_textures_white-noise_solution2.png).
Mitigating the issue by adding an arbitrary value.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_textures_white-noise_solution3.png).
Mitigating the issue by taking the absolute value.

### Uniqueness

Section anchor. ^rst-f1bc464cc56a6bc2

The random values of the Value output and the random colors of the Color output are not
guaranteed to be unique. This means that two different input seeds may result in the same
random value and/or the same random color being generated.

## Examples

Section anchor. ^rst-8908c194fc2b05b5

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_textures_white-noise_solution1.png).
Generating cell noise using the *Snap* vector operation and the *White Noise* node.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/textures/white_noise.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/shader_nodes/textures/white_noise.html)
