---
title: "Set Geometry Bundle Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/geometry/write/set_geometry_bundle.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/write/set_geometry_bundle.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/write/set_geometry_bundle.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Set Geometry Bundle
Reference anchor: `bpy.types.GeometryNodeSetGeometryBundle`. ^rst-34c532366c48e35d

# Set Geometry Bundle Node

Section anchor. ^rst-f70a1471be766ecf

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeSetGeometryBundle.webp).
> Figure option: :align: right
> Figure option: :alt: Set Geometry Bundle node.
The *Set Geometry Bundle* node stores a bundle on a geometry.

Bundles can store arbitrary data alongside geometry, allowing information to
be passed between node groups, modifiers, and objects without modifying the geometry itself.

The bundle stored on a geometry can later be retrieved with the
[Get Geometry Bundle](../read/get_geometry_bundle.md) node.

## Inputs

Section anchor. ^rst-4625dd8b214bedbb

**Geometry**
Geometry on which to store the bundle.

**Bundle**
Bundle to store on the geometry.

## Outputs

Section anchor. ^rst-e06a9937a4631baf

**Geometry**
The input geometry with the bundle attached.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/write/set_geometry_bundle.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/geometry/write/set_geometry_bundle.html)
