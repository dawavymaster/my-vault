---
title: "Normal Map Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/shader_nodes/displacement/normal_map.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/displacement/normal_map.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/displacement/normal_map.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.ShaderNodeNormalMap`. ^rst-cbbd09c47c1aa0d1

# Normal Map Node

Section anchor. ^rst-4a8d1d72d52bab91

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_ShaderNodeNormalMap.webp).
> Figure option: :align: right
> Figure option: :alt: Normal Map Node.
The *Normal Map* node generates a perturbed normal from an RGB normal map image.
This is usually chained with an *Image Texture* node in the color input,
to specify the normal map image. For tangent space normal maps,
the UV coordinates for the image must match,
and the image texture should be set to *Non-Color* mode to give correct results.

## Inputs

Section anchor. ^rst-91a080332db7fa43

**Strength**
Strength of the normal mapping effect.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_vector_normal-map_strength.jpg).
Strength is set to 0, 0.5, 1, 2 (from left to right).

**Color**
RGB color that encodes the normal map in the specified space.

## Properties

Section anchor. ^rst-53407c235084421a

**Space**
The input RGB color can be in one of three spaces: Tangent, Object and World space.
Tangent space normal maps are the most common, as they support object transformation and mesh deformations.
Object space normal maps keep sticking to the surface under object transformations,
while World normal maps do not.
**Convention**
Blender uses the OpenGL convention by default for rendering and baking, where the Y axis in
the green channel points up. The DirectX convention can be used for normal maps from other
software, that assumes the Y axis points down.
**Base**
Base surface that the normal map is applied relative to, when displacement is used.

**:Original Base:**
The smooth, undisplaced base surface normal and tangents, for a
displacement map and normal map that match.
**:Displaced Base:**
The displaced surface normal and tangents, to apply a normal
map in addition to displacement.

**UV Map**
Name of the UV map to derive normal mapping tangents from. When chained with an Image Texture node,
this UV map should be the same as the UV map used to map the texture.

## Outputs

Section anchor. ^rst-17883f0f15f40024

**Normal**
Normal that can be used as an input to BSDF nodes.

## Example

Section anchor. ^rst-2eeab2ed19b5411d

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_vector_normal-map_example.jpg).
> Figure option: :align: center
The Normal Map Strength is set to 1.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/displacement/normal_map.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/shader_nodes/displacement/normal_map.html)
