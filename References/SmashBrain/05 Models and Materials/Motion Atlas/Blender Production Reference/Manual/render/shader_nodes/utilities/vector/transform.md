---
title: "Vector Transform Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/shader_nodes/utilities/vector/transform.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/utilities/vector/transform.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/utilities/vector/transform.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.types.ShaderNodeVectorTransform`. ^rst-f7cba36bd313cd54

# Vector Transform Node

Section anchor. ^rst-a7bf72abc9bbc619

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_ShaderNodeVectorTransform.webp).
> Figure option: :align: right
> Figure option: :alt: Vector Transform node.
The *Vector Transform* node allows converting a vector, point, or normal between
world, camera, object, and light coordinate spaces.

## Inputs

Section anchor. ^rst-2ed1e4a9e04347c9

**Vector Input**
Standard vector input.

## Properties

Section anchor. ^rst-46f4fccb20c2a7dd

**Type**
Specifies the input/output type.

Vector, Point, Normal.
**Convert From**
Coordinate Space to convert from:

World, Object, Camera, Light *(EEVEE Only)*.
**Convert To**
Coordinate Space to convert to:

World, Object, Camera, Light *(EEVEE Only)*.

**Note**
*Light* space represents the object coordinate space of the light source currently being evaluated.
When converting from or to Light space,
this node must be used alongside [Light Accumulation](../../shader/light_accumulation.md#^rst-c030867673522fd7).

## Outputs

Section anchor. ^rst-1883225af93a1162

**Vector Output**
The transformed output vector.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/utilities/vector/transform.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/shader_nodes/utilities/vector/transform.html)
