---
title: "Wave Texture Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/texture/wave.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/texture/wave.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/texture/wave.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Wave Texture
# Wave Texture Node

Section anchor. ^rst-74a079189fb1153b

**Note**
This node is ported from shader nodes. The manual and images are
referencing the shader version of the node.
This node accepts field inputs and outputs.
When not connected the Vector input has an implicit `position` attribute value.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_ShaderNodeTexWave.webp).
> Figure option: :align: right
> Figure option: :alt: Wave Texture Node.
The *Wave Texture* node adds procedural bands or rings with noise distortion.

**Hint**
In general, textures can be distorted by mixing their texture coordinates with another texture.
The distortion built into the *Wave Texture Node* uses the *Color* output of the
[Noise Texture Node](../../../render/shader_nodes/textures/noise.md).

To replicate this, center its value range around zero, multiply it by a factor proportional to
*Distortion*/*Scale* and add the result onto the texture coordinates.
*Detail*, *Detail Scale* and *Roughness* of the *Wave Texture Node* correspond to the inputs on the
[Noise Texture Node](../../../render/shader_nodes/textures/noise.md).

## Inputs

Section anchor. ^rst-958aa854ed29bc32

**Vector**
Texture coordinate to sample texture at;
defaults to Generated texture coordinates if the socket is left unconnected.
**Scale**
Overall texture scale.
**Distortion**
Amount of distortion of the wave.

**Hint**
In general, textures can be distorted by mixing their texture coordinates with another texture.
The distortion built into the *Wave Texture Node* uses the *Color* output of the
[Noise Texture Node](../../../render/shader_nodes/textures/noise.md).

To replicate this, center its value range around zero, multiply it by a factor proportional to
*Distortion*/*Scale* and add the result onto the texture coordinates.
*Detail*, *Detail Scale*, and *Roughness* of the *Wave Texture Node* correspond to the inputs on the
[Noise Texture Node](../../../render/shader_nodes/textures/noise.md).
**Detail**
Amount of distortion noise detail.
**Detail Scale**
Scale of distortion noise.
**Roughness**
Blend between a smoother noise pattern, and rougher with sharper peaks.
**Phase Offset**
Position of the wave along the *Bands Direction*.
This can be used as an input for more control over the distortion.

## Properties

Section anchor. ^rst-88f9cef1c3333340

**Type**
*Bands* or *Rings* shaped waves.
**Bands/Rings Direction**
The axis the bands or rings propagate from i.e. which axis they are perpendicular to.
When using *Bands* a *Diagonal* axis is an option and when using *Rings* the rings
can propagate outwards from a single point by using *Spherical* direction.
**Wave Profile**
Controls the look of the wave type.

- :Saw: Uses a sawtooth profile.
- :Sine: Uses the standard sine profile.

## Outputs

Section anchor. ^rst-46098b48d2a27b95

**Color**
Texture color output.
**Factor**
Texture intensity output.

## Examples

Section anchor. ^rst-76717f66ba512040

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_textures_wave_example.png).
Wave Texture.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/texture/wave.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/texture/wave.html)
