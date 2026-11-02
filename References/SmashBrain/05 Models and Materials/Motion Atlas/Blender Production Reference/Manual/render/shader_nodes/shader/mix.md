---
title: "Mix Shader"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/shader_nodes/shader/mix.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/shader/mix.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/shader/mix.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.ShaderNodeMixShader`. ^rst-2ee7125bf777571a

# Mix Shader

Section anchor. ^rst-fc7ba0a2a172ea4d

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_ShaderNodeMixShader.webp).
> Figure option: :align: right
> Figure option: :alt: Mix Shader node.
The *Mix Shader* node blends between two shaders based on a *Factor* value.
When *Factor* is 0.0, only the first shader is visible; at 1.0, only the second.
Values between produce a blend of both.

This node is the central hub for most material layering workflows —
it is used with the [Fresnel](../input/fresnel.md) or
[Layer Weight](../input/layer_weight.md) nodes to create
angle-dependent materials (plastic coatings, glass, edge effects), with textures
to mix surface details, or with vertex colors and masks for game-ready assets.

For mixing colors rather than shaders, use the
[Mix Node](../color/mix.md) instead.

## Inputs

Section anchor. ^rst-e74ada6439f09ea8

**Shader**
Standard shader input. The node provides two shader inputs:
the top socket is the first shader (visible when *Factor* is 0.0),
the bottom socket is the second shader (visible when *Factor* is 1.0).
**Factor**
Blend weight in the range 0.0 to 1.0. Controls the visibility of each shader:
0.0 shows only the first shader, 1.0 shows only the second.
Typically driven by a Fresnel, Layer Weight, texture, or vertex color node.

## Properties

Section anchor. ^rst-4f8c51e4ce379cd4

This node has no properties.

## Outputs

Section anchor. ^rst-1883225af93a1162

**Shader**
Standard shader output. Connect this to the *Surface* input of a *Material Output* node.

## Examples

Section anchor. ^rst-a3a0b808ba035105

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_shader_mix_example.jpg).
A mix of a glossy and a diffuse shader makes a nice ceramic material.

### Common Factor Sources

Section anchor. ^rst-28a44510fc697c21

The *Factor* input can be driven by many different nodes, each producing a different visual result:

- [Fresnel](../input/fresnel.md) — creates angle-dependent mixing
where the second shader dominates at grazing angles. Ideal for glossy coatings and glass.
- [Layer Weight](../input/layer_weight.md) — offers both Fresnel
(IOR-based) and Facing (geometric) weight outputs with a simpler 0.0–1.0 input range.
- *Image Texture* or *Noise Texture* — drives the mix with grayscale values,
creating textured transitions or procedural wear effects.
- *Vertex Color* or *Attribute* — enables per-vertex control of material blending,
commonly used in game assets for terrain blending or damage maps.

Mixing shaders can increase render noise compared to a single shader
because Cycles uses the *Factor* to probabilistically select which shader
to evaluate for each ray. For simple color blending (e.g. combining two
colors for the same roughness), use a [Mix Node](../color/mix.md)
to blend colors before feeding them into a single BSDF — this is often more
efficient and produces less noise.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/shader/mix.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/shader_nodes/shader/mix.html)
