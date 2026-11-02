---
title: "IES Texture Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/shader_nodes/textures/ies.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/textures/ies.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/textures/ies.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.ShaderNodeTexIES`. ^rst-71f3ad2ccf4e8d19

# IES Texture Node

Section anchor. ^rst-29a776f647362191

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_ShaderNodeTexIES.webp).
> Figure option: :align: right
> Figure option: :alt: Gradient Texture Node.
The *IES Texture* is used to match real world lights based on IES files
(IES (Illuminating Engineering Society of North America)).
IES files store the directional intensity distribution of light sources.

## Inputs

Section anchor. ^rst-063e38d98d6ffe50

**Vector**
Texture coordinate for lookup in the light distribution.
Defaults to the normal.
**Strength**
Light strength multiplier.

## Properties

Section anchor. ^rst-d6a311b102b2073b

**Mode**
The location to load the IES file from.

- :Internal: Use IES profile from a file embedded in a text data-block in the blend-file, for easy distribution.
- :External: Load IES profile from a file on the drive.

## Outputs

Section anchor. ^rst-20bbde20235969a4

**Factor**
Light intensity, typically plugged into the Strength input of an Emission node.

## Examples

Section anchor. ^rst-cf8cdbfdffe6a31c

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_textures_ies_example.jpg).
Lights with different IES profiles.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/textures/ies.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/shader_nodes/textures/ies.html)
