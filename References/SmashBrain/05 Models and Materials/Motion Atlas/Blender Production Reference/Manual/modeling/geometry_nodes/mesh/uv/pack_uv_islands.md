---
title: "Pack UV Islands Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/mesh/uv/pack_uv_islands.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/uv/pack_uv_islands.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/uv/pack_uv_islands.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Pack UV Islands
Reference anchor: `bpy.types.GeometryNodeUVPackIslands`. ^rst-80162c676bed155b

# Pack UV Islands Node

Section anchor. ^rst-fc401139b233f06a

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeUVPackIslands.webp).
> Figure option: :align: right
> Figure option: :alt: Pack UV Islands node.
The *Pack UV Islands* node rearranges UV islands so they efficiently fill a given UV space.
It scales, translates, and optionally rotates islands while keeping a defined margin between them.
This is useful for procedurally optimizing UV layouts inside Geometry Nodes workflows,
such as generating texture atlases or preparing geometry for baking.

**Tip**
Unlike the [UV Editor operator](../../../meshes/uv/editing.md#^rst-8620d4b2aca9e97c), this node works non-destructively and can be driven
by procedural inputs, making it suitable for automated or parametric UV generation.

## Inputs

Section anchor. ^rst-d289e2f817e758e0

**UV**
The UV map to pack. The topology of UV islands is determined from this input.

**Selection**
Faces to consider when packing islands.
Only UV islands that include at least one selected face are affected.
UVs belonging exclusively to unselected faces remain unchanged.

**Margin**
The distance to leave between UV islands, expressed in UV space units.

**Rotate**
Allow rotating islands to achieve a more efficient packing result.

**Method**
Determines how the shape of each island is evaluated during packing.

**:Bounding Box:**
Uses the axis-aligned bounding box of each island.
This is the fastest method but may be less space-efficient.
**:Convex Hull:**
Uses the convex hull of each island.
This method will not place islands inside holes and provides a balance
between accuracy and performance.
**:Exact Shape:**
Uses the full island shape, including concave regions and holes.
This produces the tightest packing but is the slowest option.

**Bottom Left**
The bottom-left corner of the region into which islands are packed.

**Top Right**
The top-right corner of the region into which islands are packed.

## Output

Section anchor. ^rst-5e56be1077722351

**UV**
The packed UVs, with islands repositioned and scaled according to the node settings.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/uv/pack_uv_islands.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/mesh/uv/pack_uv_islands.html)
