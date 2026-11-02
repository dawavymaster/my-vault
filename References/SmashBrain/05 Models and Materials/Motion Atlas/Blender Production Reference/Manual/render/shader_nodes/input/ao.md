---
title: "Ambient Occlusion Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/shader_nodes/input/ao.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/input/ao.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/input/ao.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.ShaderNodeAmbientOcclusion`. ^rst-ee0c481de9633227

# Ambient Occlusion Node

Section anchor. ^rst-27e91c2f6e655eae

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_ShaderNodeAmbientOcclusion.webp).
> Figure option: :align: right
> Figure option: :alt: Ambient Occlusion node.
The *Ambient Occlusion* node computes how much the hemisphere above the shading point is occluded.
This can be used for procedural texturing, for example to add weathering effects to corners only.

For Cycles, this is an expensive shader and can slow down render significantly.
If render time is a concern, using Pointiness from the Geometry node or baking Ambient Occlusion will result
in faster renders.

**Note**
**Cycles Only**
**The Ambient Occlusion node will not produce a valid result when:**
- The object is either a [Caustic caster](../../cycles/object_settings/object_data.md#^rst-81ba1c4afe4d65c2)
or [Caustic receiver](../../cycles/object_settings/object_data.md#^rst-46e05c103da2ce42) while the scene
contains an active [Caustic caster](../../cycles/object_settings/object_data.md#^rst-81ba1c4afe4d65c2),
[Caustic receiver](../../cycles/object_settings/object_data.md#^rst-46e05c103da2ce42), and
[Shadow Caustic Light](../../cycles/light_settings.md#^rst-26b548e7c5659e6b).
- [Open Shading Language](../../cycles/osl/index.md) is active while using the OptiX rendering backend.

**Note**
**EEVEE Only**
The Ambient Occlusion node uses a screen space implementation which inherits the same
[limitations](../../eevee/limitations/limitations.md#^rst-dddbb13fa7126092) as the other screen space effects.

**See also**
The [bpy.types.ViewLayer.use_pass_ambient_occlusion](../../layers/passes.md#^rst-3155f15f5e284db7) pass gives occlusion factors
across the whole render for use in compositing.

## Inputs

Section anchor. ^rst-c4130ee21af93867

**Color**
Tint for AO output color.
**Distance**
Distance up to which other objects are considered to occlude the shading point.
**Normal**
Normal used for ambient occlusion; if nothing is connected the default shading normal is used.

## Properties

Section anchor. ^rst-aeeda93eecf3a99b

**Samples**
Number of samples to use for ray-traced ambient occlusion sampling.
Keep as low as possible for optimal performance.
**Inside**
Detect convex rather than concave shapes, by computing occlusion inside mesh.
**Only Local **Cycles Only****
Only detect occlusion from the object itself, and not others.

## Outputs

Section anchor. ^rst-b5805987aaa322bd

**Color**
Ambient occlusion with color tint.
**AO**
Ambient occlusion factor without color tint.

## Example

Section anchor. ^rst-cdff42998c59db92

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_input_ao_example.jpg).
White AO shader.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/input/ao.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/shader_nodes/input/ao.html)
