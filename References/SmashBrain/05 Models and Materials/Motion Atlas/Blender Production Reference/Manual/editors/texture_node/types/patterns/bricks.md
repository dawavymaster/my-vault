---
title: "Bricks Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/texture_node/types/patterns/bricks.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/texture_node/types/patterns/bricks.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/texture_node/types/patterns/bricks.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.types.TextureNodeBricks`. ^rst-f3fbd77946a00613

# Bricks Node

Section anchor. ^rst-32ed5148ddf971c6

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_TextureNodeBricks.webp).
> Figure option: :align: right
> Figure option: :alt: Bricks node.
The Bricks node creates a brick-like pattern.

## Inputs

Section anchor. ^rst-17811d4e6e40dd4f

**Bricks 1, Bricks 2**
Sets the color range of the bricks. Brick colors are chosen randomly between these two colors.
**Mortar**
Sets the mortar color, in between the bricks.
**Thickness**
Sets the thickness of the mortar.
**Bias**
The bias of randomly chosen colors,
between (-1 to 1). -1 Makes all bricks Color 1, and a value of 1 makes them all Color 2.
**Brick Width**
Sets the horizontal size of all the bricks.
**Row Height**
Sets the vertical size of all the bricks.

## Properties

Section anchor. ^rst-53407c235084421a

**Offset**
The relative offset of the next row of bricks.
**Frequency**
Offset every N rows. The brick pattern offset repeats every N rows.
**Squash**
Scales the bricks in every N rows by this amount.
**Frequency**
Squash every N rows.

## Outputs

Section anchor. ^rst-6d41f437e423d226

**Color**
Standard color output.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/texture_node/types/patterns/bricks.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/texture_node/types/patterns/bricks.html)
