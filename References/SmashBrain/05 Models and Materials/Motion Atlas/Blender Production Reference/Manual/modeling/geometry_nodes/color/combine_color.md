---
title: "Combine Color Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/color/combine_color.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/color/combine_color.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/color/combine_color.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.FunctionNodeCombineColor`. ^rst-270b49b78d0802e6

**Source index terms:** Geometry Nodes; Combine Color
> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/color/combine_color.rst#L3).

# Combine Color Node

Section anchor. ^rst-5f84d8c0c0337f01

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_FunctionNodeCombineColor.webp).
> Figure option: :align: right
> Figure option: :alt: Combine Color Node.
Combines four grayscale channels into one color image,
based on a particular [Color Model](../../../glossary/index.md#^rst-8f08fd3ea27bdb65).

## Inputs

Section anchor. ^rst-b5966dcc54711a53

The inputs of this node depend on the Mode property (see below).

**Alpha**
The opacity of the output color.

## Properties

Section anchor. ^rst-d6a311b102b2073b

**Mode**
The color model to use.

- :RGB: Red, Green, Blue.
- :HSV: Hue, Saturation, Value.
- :HSL: Hue, Saturation, Lightness.

## Output

Section anchor. ^rst-057bfb7d8d0a3893

**Color**
Standard color output.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/color/combine_color.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/color/combine_color.html)
