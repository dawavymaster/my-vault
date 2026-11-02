---
title: "Map Range Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/shader_nodes/utilities/math/map_range.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/utilities/math/map_range.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/utilities/math/map_range.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.types.ShaderNodeMapRange`. ^rst-186ca63168ed52d6

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/utilities/math/map_range.rst#L2).

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/utilities/math/map_range.rst#L4).

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/utilities/math/map_range.rst#L5).

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/utilities/math/map_range.rst#L6).

# Map Range Node

Section anchor. ^rst-c4ab0f71cec176a3

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_ShaderNodeMapRange.webp).
> Figure option: :align: right
> Figure option: :alt: Map Range Node.
The *Map Range* node remaps a value from a range to a target range.

## Inputs

Section anchor. ^rst-eaf6780b0f39b54f

**Value/Vector**
The input value or vector to be remapped.
**From Min**
The lower bound of the range to remap from.
**From Max**
The higher bound of the range to remap from.
**To Min**
The lower bound of the target range.
**To Max**
The higher bound of the target range.
**Steps**
The number of values allowed between *To Min* and *To Max* when using *Stepped Linear* interpolation.
A higher value will give a smoother interpolation while lower values will progressively quantize the input.

## Properties

Section anchor. ^rst-532d9d798f62bf99

**Data Type**
Map Range supports both Float and Vector data types. Changing the data type will
also update the sockets to reflect the data type chosen.

**Interpolation Type**
The mathematical method used to transition between gaps in the numerical inputs.

- :Linear: Linear interpolation between From Min and From Max values.
- :Stepped Linear: Stepped linear interpolation between From Min and From Max values.
- :Smooth Step: Smooth Hermite edge interpolation between From Min and From Max values.
- :Smoother Step: Smoother Hermite edge interpolation between From Min and From Max values.

**Clamp**
If enabled, the output is clamped to the target range.

## Outputs

Section anchor. ^rst-e6899a0e2436ac9b

**Result/Vector**
The input value after remapping.

## Examples

Section anchor. ^rst-a162bfda6b0f78fa

The *Noise Texture* node outputs a value in the range [0, 1].
We can use the *Map Range* node to remap this value into the range [-1, 1].

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_converter_map-range_example.jpg).
Example of Map Range node.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/utilities/math/map_range.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/shader_nodes/utilities/math/map_range.html)
