---
title: "Dual Mesh Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/mesh/operations/dual_mesh.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/operations/dual_mesh.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/operations/dual_mesh.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Dual Mesh
Reference anchor: `bpy.types.GeometryNodeDualMesh`. ^rst-f2b792d9e6a32c00

# Dual Mesh Node

Section anchor. ^rst-2ca8185e1c9dc239

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeDualMesh.webp).
> Figure option: :align: right
> Figure option: :alt: Dual Mesh node.
The *Dual Mesh Node* converts a mesh into its dual, i.e. faces are turned into
vertices and vertices are turned into faces. This also means that attributes
which were on the face domain are transferred to the point domain in the dual mesh.

**Warning**
The Dual Mesh node only works on manifold geometry. To work with non-manifold geometry
it's best to remesh the geometry first.

## Inputs

Section anchor. ^rst-45e3479462aab11c

**Mesh**
Standard geometry input.

**Keep Boundaries**
Keeps the non-manifold boundaries of the input mesh in place, by creating
extra geometry, and avoiding the dual mesh transformation there.

## Output

Section anchor. ^rst-0c5f97224d884fa8

**Dual Mesh**
Standard geometry output.

## Examples

Section anchor. ^rst-5187a711e3e793c1

The *Dual Mesh Node* combines nicely with triangulated meshes. In this case
an Ico Sphere is used, which is made up of nice and evenly spaced triangles.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_geometry-nodes_dual-mesh_icosphere.png).

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/operations/dual_mesh.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/mesh/operations/dual_mesh.html)
