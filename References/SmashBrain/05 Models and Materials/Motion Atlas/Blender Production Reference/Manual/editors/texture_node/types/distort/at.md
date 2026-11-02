---
title: "At Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/texture_node/types/distort/at.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/texture_node/types/distort/at.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/texture_node/types/distort/at.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.types.TextureNodeAt`. ^rst-ccda2db3559bcb35

# At Node

Section anchor. ^rst-e3612639e738abab

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_TextureNodeAt.webp).
> Figure option: :align: right
> Figure option: :alt: At node.
Returns the color of a texture at the specified coordinates.

## Inputs

Section anchor. ^rst-17811d4e6e40dd4f

**Texture**
Standard color input.
**Coordinates**
The point at which to sample the color. For images, the space is between -1 and 1 for X and Y.
If the coordinates are not spatially varying, the node will return a single color.

## Properties

Section anchor. ^rst-709d0741c5c86e1e

This node has no properties.

## Outputs

Section anchor. ^rst-ca25c01d63546b2d

**Texture**
Standard color output.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/texture_node/types/distort/at.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/texture_node/types/distort/at.html)
