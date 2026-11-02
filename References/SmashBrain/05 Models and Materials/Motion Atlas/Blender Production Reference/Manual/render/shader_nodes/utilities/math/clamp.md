---
title: "Clamp Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/shader_nodes/utilities/math/clamp.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/utilities/math/clamp.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/utilities/math/clamp.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.types.ShaderNodeClamp`. ^rst-bed560ca97c5b49a

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/utilities/math/clamp.rst#L2).

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/utilities/math/clamp.rst#L3).

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/utilities/math/clamp.rst#L4).

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/utilities/math/clamp.rst#L5).

# Clamp Node

Section anchor. ^rst-9d78009aaf7541f0

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_ShaderNodeClamp.webp).
> Figure option: :align: right
> Figure option: :alt: Clamp Node.
The *Clamp* node clamps a value between a minimum and a maximum.

## Inputs

Section anchor. ^rst-91a080332db7fa43

**Value**
The input value to be clamped.
**Min**
The minimum value.
**Max**
The maximum value.

## Properties

Section anchor. ^rst-9a876201842db5dd

**Clamp Type**
Method to clamp.

**:Min Max:**
Constrain values between Min and Max. When Min is greater than Max,
Result always outputs Max, irrespective of the input value.
**:Range:**
Constrain values between Min and Max. When Min is greater than Max,
constrain between Max and Min instead.

## Outputs

Section anchor. ^rst-e4268064b94d3d13

**Result**
The input value after clamping.

## Examples

Section anchor. ^rst-eb6282e6be431038

The *Voronoi Texture* node outputs a value whose minimum is zero.
We can use the *Clamp* node to clamp this value such that the minimum is 0.2.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_converter_clamp_example.jpg).
Example of Clamp node.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/utilities/math/clamp.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/shader_nodes/utilities/math/clamp.html)
