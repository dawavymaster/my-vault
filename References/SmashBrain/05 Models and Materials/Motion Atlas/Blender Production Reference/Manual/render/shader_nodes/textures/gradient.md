---
title: "Gradient Texture Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/shader_nodes/textures/gradient.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/textures/gradient.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/textures/gradient.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.ShaderNodeTexGradient`. ^rst-acd701c01020adcd

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/textures/gradient.rst#L2).

# Gradient Texture Node

Section anchor. ^rst-c194ce8af91fa120

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_ShaderNodeTexGradient.webp).
> Figure option: :align: right
> Figure option: :alt: Gradient Texture Node.
The *Gradient Texture* node generates interpolated color and intensity values based on the input vector.

## Inputs

Section anchor. ^rst-2ed1e4a9e04347c9

**Vector**
Texture coordinate to sample texture at;
defaults to Generated texture coordinates if the socket is left unconnected.

## Properties

Section anchor. ^rst-1dd00a087c43e303

**Gradient Type**
Controls the type of gradient generated.

- :Linear: Directly outputs the input X coordinate.
- :Quadratic: Interpolates the input X coordinate quadratically.
- :Easing: Uses a combination of quadratic and linear interpolation
to generate a smooth gradient from the input X coordinate.
- :Diagonal: Averages the input X and Y coordinates.
- :Spherical: Creates an inverse gradient using the length of the input vector; the maximum value is at (0, 0, 0).
- :Quadratic Sphere: The same as Spherical, except interpolated quadratically.
- :Radial: Outputs a value based on the angle of the input around the Z axis.

## Outputs

Section anchor. ^rst-0a9edfd3162e9a80

**Color**
Texture color output.
**Factor**
Texture intensity output.

## Examples

Section anchor. ^rst-9ca2b53c094d09d4

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_textures_gradient_example.jpg).
> Figure option: :width: 200px
Gradient texture using object coordinates.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/textures/gradient.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/shader_nodes/textures/gradient.html)
