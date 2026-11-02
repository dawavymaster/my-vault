---
title: "Get Geometry Bundle Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/geometry/read/get_geometry_bundle.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/read/get_geometry_bundle.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/read/get_geometry_bundle.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Get Geometry Bundle
Reference anchor: `bpy.types.GeometryNodeGetGeometryBundle`. ^rst-eee7f0af4e5781e0

# Get Geometry Bundle Node

Section anchor. ^rst-d0f652798a93ffb9

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeGetGeometryBundle.webp).
> Figure option: :align: right
> Figure option: :alt: Get Geometry Bundle node.
The *Get Geometry Bundle* node extracts the bundle stored on a geometry.

Bundles can store arbitrary data alongside geometry, allowing information to
be passed between node groups, modifiers, and objects without modifying the geometry itself.

## Inputs

Section anchor. ^rst-91a080332db7fa43

**Geometry**
Geometry from which to retrieve the bundle.

**Remove**
Removes the bundle from the geometry after extracting it.

This can improve performance by avoiding unnecessary copies when the
bundle is no longer needed.

## Outputs

Section anchor. ^rst-e06a9937a4631baf

**Geometry**
The input geometry.

If *Remove* is enabled, the output geometry no longer contains the
extracted bundle.

**Bundle**
The bundle stored on the input geometry.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/read/get_geometry_bundle.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/geometry/read/get_geometry_bundle.html)
