---
title: "Separate Color Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/shader_nodes/color/separate_color.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/color/separate_color.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/color/separate_color.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.ShaderNodeSeparateColor`. ^rst-0253b23d8a995d1a

# Separate Color Node

Section anchor. ^rst-3abc76f456273fe3

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_ShaderNodeSeparateColor.webp).
> Figure option: :align: right
> Figure option: :alt: Separate Color Node.
Splits a color into its channels,
based on a particular [Color Model](../../../glossary/index.md#^rst-8f08fd3ea27bdb65).

## Inputs

Section anchor. ^rst-2ed1e4a9e04347c9

**Color**
Standard color input.

## Properties

Section anchor. ^rst-46f4fccb20c2a7dd

**Mode**
The color model to output.

- :RGB: Red, Green, Blue.
- :HSV: Hue, Saturation, Value.
- :HSL: Hue, Saturation, Lightness.

## Outputs

Section anchor. ^rst-366d8d5ae34debe0

The outputs of this node depend on the Mode property (see above).

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/color/separate_color.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/shader_nodes/color/separate_color.html)
