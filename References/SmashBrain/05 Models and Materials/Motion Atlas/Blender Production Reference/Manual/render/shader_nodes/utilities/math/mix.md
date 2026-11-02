---
title: "Mix Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/shader_nodes/utilities/math/mix.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/utilities/math/mix.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/utilities/math/mix.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.types.ShaderNodeMix`. ^rst-7a1662c4f3b59616

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/utilities/math/mix.rst#L2).

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/utilities/math/mix.rst#L3).

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/utilities/math/mix.rst#L4).

# Mix Node

Section anchor. ^rst-eaa51a5a678f8bf9

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/utilities/math/mix.rst#L10).

The *Mix Node* mixes values, colors and vectors inputs
using a factor to control the amount of interpolation.
The *Color* mode has additional blending modes.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_shader_mix_node.jpg).
> Figure option: :align: center
> Figure option: :alt: Mix Node.
## Inputs

Section anchor. ^rst-4625dd8b214bedbb

**Factor**
Controls the amount of mixing between the `A` and `B` inputs.
**A/B**
The two inputs that are mixed together.

## Properties

Section anchor. ^rst-cc94cb0e8a22d7be

**Data Type**
The data type that is used for mixing.
The node supports float, vector, color, and rotation data types.

**Factor Mode (Vector only)**
The factor mode can be set to *Uniform* and *Non-Uniform*.
In uniform mode, a single float controls the factor.
In non-uniform mode, a vector controls the factor for
each XYZ channel separately.

**Mix (Color only)**
The Blend modes can be selected in the select menu.
See [Color Blend Modes](../../../../glossary/index.md#^rst-7db04645b0aabb8d) for details on each blending mode.

Add, Subtract, Multiply, Screen, Divide, Difference,
Darken, Lighten, Overlay, Color Dodge, Color Burn,
Hue, Saturation, Value, Color, Soft Light, Linear Light

**Clamp Factor**
Limit the factor value between 0.0 and 1.0. If this option is
unchecked then the node operates using *Extrapolation*.

**Clamp Result (Color only)**
Limit the Result to the range between 0.0 and 1.0.

## Outputs

Section anchor. ^rst-17883f0f15f40024

**Result**
Output the result of the mix using the data type selected.

## Examples

Section anchor. ^rst-b8a36817713ed99b

See the [Mix Color Node](../../color/mix.md) for additional examples.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/utilities/math/mix.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/shader_nodes/utilities/math/mix.html)
