---
title: "Normal Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/shader_nodes/utilities/vector/normal.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/utilities/vector/normal.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/utilities/vector/normal.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.types.ShaderNodeNormal`. ^rst-13421bf285990b96

# Normal Node

Section anchor. ^rst-322f448c20a5d5ef

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_ShaderNodeNormal.webp).
> Figure option: :align: right
> Figure option: :alt: Normal Node.
The Normal node generates a normal vector and a dot product.

## Inputs

Section anchor. ^rst-17811d4e6e40dd4f

**Normal**
Normal vector input.

## Properties

Section anchor. ^rst-45bd17590ac71e61

**Normal Direction**
To manually set a fixed normal direction vector.
**LMB** click and drag on the sphere to set the direction of the normal.
Holding **Ctrl** while dragging snaps to 45 degree rotation increments.

## Outputs

Section anchor. ^rst-ca25c01d63546b2d

**Normal**
Normal vector output.
**Dot**
Dot product output. The dot product is a scalar value.

  - If two normals are pointing in the same direction the dot product is 1.
  - If they are perpendicular the dot product is zero (0).
  - If they are antiparallel (facing directly away from each other) the dot product is -1.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/utilities/vector/normal.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/shader_nodes/utilities/vector/normal.html)
