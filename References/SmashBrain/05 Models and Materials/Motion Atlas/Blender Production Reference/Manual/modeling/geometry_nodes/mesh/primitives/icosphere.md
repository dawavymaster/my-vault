---
title: "Icosphere Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/mesh/primitives/icosphere.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/primitives/icosphere.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/primitives/icosphere.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Ico Sphere
Reference anchor: `bpy.types.GeometryNodeMeshIcoSphere`. ^rst-23d36a3c56e60bd0

# Icosphere Node

Section anchor. ^rst-1767872a4a7bfd6c

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeMeshIcoSphere.webp).
> Figure option: :align: right
> Figure option: :alt: Icosphere Node.
The *Icosphere* node generates a spherical mesh that consists of equally sized triangles.

## Inputs

Section anchor. ^rst-2ed1e4a9e04347c9

**Radius**
Distance of the vertices from the origin.

**Subdivisions**
Number of subdivisions on top of the most basic icosphere.
The number of faces quadruple with every subdivision.

## Outputs

Section anchor. ^rst-32b9987fab84dd56

**Mesh**
Standard geometry output.

**UV Map**
A 2D vector representing the default X/Y coordinates of the [UV Map](../../../../glossary/index.md#^rst-41c43d8f0e1a0e27) for the primitive's shape.
This can be connected to the [Store Named Attribute Node](../../attribute/store_named_attribute.md),
to be used once the Geometry Nodes Modifier get applied.
The UV map must be stored on the face corner in order to be accessed.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/primitives/icosphere.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/mesh/primitives/icosphere.html)
