---
title: "Bump Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/shader_nodes/displacement/bump.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/displacement/bump.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/displacement/bump.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.ShaderNodeBump`. ^rst-e7c5a3c9ed4144e0

# Bump Node

Section anchor. ^rst-077ed37f46fd6140

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_ShaderNodeBump.webp).
> Figure option: :align: right
> Figure option: :alt: Bump Node.
The *Bump* node generates a perturbed normal from a height texture, for bump mapping.
The height value will be sampled at the shading point and two nearby points
on the surface to determine the local direction of the normal.

## Inputs

Section anchor. ^rst-063e38d98d6ffe50

**Strength**
Strength of the bump mapping effect, interpolating between no bump mapping and full bump mapping.
**Distance**
Multiplier for the height value to control the overall distance for bump mapping.
**Filter Width**
Filter width in pixels, used to compute the bump mapping direction. For most textures
the default value of 0.1 enables subpixel filtering for stable results. For stepwise
textures a larger filter width can be used to get a bevel like effect on edges.

This input only supports a fixed value, it can not vary across the surface.
**Height**
Scalar value giving the height offset from the surface at the shading point; this is where you plug in textures.
**Normal**
Standard normal input.

## Properties

Section anchor. ^rst-62515b96f5614a0d

**Invert**
Invert the bump mapping, to displace into the surface instead of out.

## Outputs

Section anchor. ^rst-2bbeec486521dcca

**Normal**
Standard normal output.

**Tip**
If the *Height* input is not connected, the node becomes a [no-op](../../cycles/optimizations/nodes.md)
that outputs its *Normal* input as is, or defaults to the geometry normal if not connected. Routing a node
group input via a no-op Bump node before doing math effectively makes it default to normal.

## Examples

Section anchor. ^rst-256c770cfa59f84a

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_vector_bump_node-setup.png).
The above node setup will only bump the diffuse part of the shader,
simulating a bumpy diffuse surface coated with a smooth glossy "glaze" layer.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_vector_bump_example.jpg).

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/displacement/bump.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/shader_nodes/displacement/bump.html)
