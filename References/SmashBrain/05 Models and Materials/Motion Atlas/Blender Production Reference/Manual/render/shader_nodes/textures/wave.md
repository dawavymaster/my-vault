---
title: "Wave Texture Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/shader_nodes/textures/wave.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/textures/wave.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/textures/wave.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.ShaderNodeTexWave`. ^rst-b18fab4dfb05ee05

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/textures/wave.rst#L2).

# Wave Texture Node

Section anchor. ^rst-08c40db51a8e28d1

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_ShaderNodeTexWave.webp).
> Figure option: :align: right
> Figure option: :alt: Wave Texture Node.
The *Wave Texture* node adds procedural bands or rings with noise distortion.

## Inputs

Section anchor. ^rst-2ed1e4a9e04347c9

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
[Noise Texture Node](noise.md).

To replicate this, center its value range around zero, multiply it by a factor proportional to
*Distortion*/*Scale* and add the result onto the texture coordinates.
*Detail*, *Detail Scale*, and *Roughness* of the *Wave Texture Node* correspond to the inputs on the
[Noise Texture Node](noise.md).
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

Section anchor. ^rst-bb8bddb70783a01d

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

Section anchor. ^rst-b5805987aaa322bd

**Color**
Texture color output.
**Factor**
Texture intensity output.

## Examples

Section anchor. ^rst-1adef0adb258251c

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_textures_wave_example.png).
Wave Texture.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/textures/wave.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/shader_nodes/textures/wave.html)
