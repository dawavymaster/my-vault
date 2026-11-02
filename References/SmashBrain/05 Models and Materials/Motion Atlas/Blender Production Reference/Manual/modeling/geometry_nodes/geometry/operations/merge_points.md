---
title: "Merge Points Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/geometry/operations/merge_points.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/operations/merge_points.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/operations/merge_points.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Merge Points
Reference anchor: `bpy.types.GeometryNodeMergePoints`. ^rst-3d077fbde6123d82

# Merge Points Node

Section anchor. ^rst-c1e06f19f9f3ce9f

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeMergePoints.webp).
> Figure option: :align: right
> Figure option: :alt: Merge Points node.
The *Merge Points* node merges selected points in a point cloud or mesh.

Points are merged independently for each unique *Merge ID*, allowing
multiple groups of points to be merged in a single operation.

## Inputs

Section anchor. ^rst-91a080332db7fa43

**Geometry**
Standard geometry input.

**Selection**
Boolean field indicating which points participate in the merge.

Unselected points are unaffected. They are neither merged into other
points nor can selected points merge into them.

**Merge ID**
Integer field defining independent merge groups.

Points with the same merge ID are merged together. Points with
different merge IDs are merged separately.

## Outputs

Section anchor. ^rst-cbd295bca3cd25dc

**Geometry**
The geometry with the selected points merged.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/operations/merge_points.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/geometry/operations/merge_points.html)
