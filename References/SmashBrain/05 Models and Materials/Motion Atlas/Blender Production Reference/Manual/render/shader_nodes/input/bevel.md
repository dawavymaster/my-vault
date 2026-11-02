---
title: "Bevel Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/shader_nodes/input/bevel.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/input/bevel.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/input/bevel.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.ShaderNodeBevel`. ^rst-57e338dfdbb2a86a

# Bevel Node

Section anchor. ^rst-23fee13213a6e7f0

**Cycles Only**

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_ShaderNodeBevel.webp).
> Figure option: :align: right
> Figure option: :alt: Bevel Node.
The Bevel shader node can be used for rendering rounded corners.
Like bump mapping, this does not modify the actual geometry, only the shading is affected.
Slight rounding on edges helps to capture specular highlights that you would also see in the real world.

Note that this is a very expensive shader, and may slow down renders
by 20% even if there is a lot of other complexity in the scene.
For that reason, we suggest to mainly use this for baking or
still frame renders where render time is not as much of an issue.
The [Bevel Modifier](../../../modeling/modifiers/generate/bevel.md) is a faster option when it works,
but sometimes fails on complex or messy geometry.

**Note**
**The Bevel node will not produce a valid result when:**

- The object is either a [Caustic caster](../../cycles/object_settings/object_data.md#^rst-81ba1c4afe4d65c2)
or [Caustic receiver](../../cycles/object_settings/object_data.md#^rst-46e05c103da2ce42) while the scene
contains an active [Caustic caster](../../cycles/object_settings/object_data.md#^rst-81ba1c4afe4d65c2),
[Caustic receiver](../../cycles/object_settings/object_data.md#^rst-46e05c103da2ce42), and
[Shadow Caustic Light](../../cycles/light_settings.md#^rst-26b548e7c5659e6b).
- [Open Shading Language](../../cycles/osl/index.md) is active while using the OptiX rendering backend.

## Inputs

Section anchor. ^rst-9e3b561ff62664ea

**Radius**
Width of the bevel effect on edges.
**Normal**
Normal to apply bevel on top of, to be combined with a [Bump Node](../displacement/bump.md)
for example. When not connected, uses the surface normal.

## Properties

Section anchor. ^rst-92d55eba732acce3

**Samples**
Number of samples to take for each shader evaluation.
More samples give more accurate results, but are also slower to render.
The default value of 4 works well for most cases, with any noise resolved by using more AA samples.

## Outputs

Section anchor. ^rst-b3ebc2cd1c4bb34a

**Normal**
Standard normal output.

## Examples

Section anchor. ^rst-c763606dba5b0c7f

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_input_bevel_example_setup.png).
A minimal node setup for working with the Bevel node.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_input_bevel_example.jpg).
Bevel shader bringing out specular highlights on the edges.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/input/bevel.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/shader_nodes/input/bevel.html)
