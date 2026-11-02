---
title: "UV Sphere Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/mesh/primitives/uv_sphere.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/primitives/uv_sphere.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/primitives/uv_sphere.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; UV Sphere
Reference anchor: `bpy.types.GeometryNodeMeshUVSphere`. ^rst-7e1ba56e0e21c1e6

# UV Sphere Node

Section anchor. ^rst-714da6c691f2e03b

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeMeshUVSphere.webp).
> Figure option: :align: right
> Figure option: :alt: UV Sphere Node.
The *UV Sphere* node generates a spherical mesh mostly out of quads except for triangles at the top and bottom.

## Inputs

Section anchor. ^rst-2ed1e4a9e04347c9

**Segments**
Horizontal resolution of the sphere.
If this is smaller than three, no mesh is generated.

**Rings**
Vertical resolution of the sphere.
If this is smaller than two, no mesh is generated.

**Radius**
Distance of vertices to the origin.

## Outputs

Section anchor. ^rst-ca25c01d63546b2d

**Mesh**
Standard geometry output.

**UV Map**
A 2D vector representing the default X/Y coordinates of the [UV Map](../../../../glossary/index.md#^rst-41c43d8f0e1a0e27) for the primitive's shape.
This can be connected to the [Store Named Attribute Node](../../attribute/store_named_attribute.md),
to be used once the Geometry Nodes Modifier get applied.
The UV map must be stored on the face corner in order to be accessed.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/primitives/uv_sphere.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/mesh/primitives/uv_sphere.html)
