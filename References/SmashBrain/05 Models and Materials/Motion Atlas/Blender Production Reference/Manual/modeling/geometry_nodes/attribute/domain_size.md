---
title: "Domain Size Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/attribute/domain_size.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/attribute/domain_size.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/attribute/domain_size.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Domain Size
Reference anchor: `bpy.types.GeometryNodeAttributeDomainSize`. ^rst-8279a782d836da92

# Domain Size Node

Section anchor. ^rst-d39c57134e0de617

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeAttributeDomainSize.webp).
> Figure option: :align: right
> Figure option: :alt: Domain Size node.
The *Domain Size* outputs the size of an attribute domain on the selected geometry type,
for example, the number of edges in a mesh, or the number of points in a point cloud.

For more information about attribute domains, see the [geometry attributes page](../attributes_reference.md#^rst-61216617675fb2cb).

## Inputs

Section anchor. ^rst-91a080332db7fa43

**Geometry**
Standard geometry input.

## Properties

Section anchor. ^rst-ce94b80f3fc45034

**Component**
Which geometry type to retrieve the domain sizes from.

## Outputs

Section anchor. ^rst-e06a9937a4631baf

**Point Count**
The size of the *Point* domain on any supported geometry.

**Edge Count**
The size of the *Edge* domain on meshes.

**Face Count**
The size of the *Face* domain on meshes.

**Face Corner Count**
The size of the *Face Corner* domain on meshes.

**Spline Count**
The size of the *Spline* domain on curves.

**Instance Count**
The number of top-level instances in the geometry. [Nested instances](../instances.md#^rst-a31d70c082d89af0)
are not considered.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/attribute/domain_size.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/attribute/domain_size.html)
