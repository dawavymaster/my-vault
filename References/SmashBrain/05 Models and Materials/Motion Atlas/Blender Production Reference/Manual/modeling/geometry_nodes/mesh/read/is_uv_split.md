---
title: "Is UV Split Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/mesh/read/is_uv_split.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/read/is_uv_split.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/read/is_uv_split.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Is UV Split
# Is UV Split Node

Section anchor. ^rst-f5840b11e247b945

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeIsUVSplit.webp).
> Figure option: :align: right
> Figure option: :alt: Is UV Split Node.
The *Is UV Split* node outputs a selection indicating which edges in a mesh are *UV splits*.
A UV split occurs when an edge connects two faces that use different UV coordinates along that edge,
causing a discontinuity in the UV map.

This node is useful for detecting UV seams, isolating edges used for UV islands, or
creating procedural operations that depend on UV boundaries.

## Inputs

Section anchor. ^rst-eaf6780b0f39b54f

**UV Map**
The UV map to evaluate for discontinuities.
This input must be a vector attribute representing the mesh's UV coordinates.

## Outputs

Section anchor. ^rst-e697f29e7a1775d0

**Is UV Split**
A selection identifying edges where the UV coordinates differ between connected faces.
True for UV seams or discontinuities; false otherwise.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/read/is_uv_split.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/mesh/read/is_uv_split.html)
