---
title: "Delete Geometry Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/geometry/operations/delete_geometry.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/operations/delete_geometry.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/operations/delete_geometry.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Delete Geometry
Reference anchor: `bpy.types.GeometryNodeDeleteGeometry`. ^rst-f7d60789b7b88274

# Delete Geometry Node

Section anchor. ^rst-bf6fd0b5f7aedcb1

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeDeleteGeometry.webp).
> Figure option: :align: center
> Figure option: :alt: Delete Geometry node.
The *Delete Geometry* node removes the selected part of a geometry.
It behaves similarly to the [Delete](../../../meshes/editing/mesh/delete.md#^rst-3d65938bc44c192f) tool in Edit Mode.
The type of elements to be deleted can be specified with the domain and mode properties.

## Inputs

Section anchor. ^rst-b5966dcc54711a53

**Geometry**
Standard geometry input.

**Selection**
Boolean field that is true for parts of the geometry to be deleted.

## Properties

Section anchor. ^rst-a02d65067e7aa069

**Domain**
The domain on which the selection field is evaluated.

**:Point:**
The selection is on the points, control points, and vertices of the geometry.
**:Edge:**
The selection is on the edges of the mesh component. The other components
are not modified.
**:Face:**
The selection is on the faces of the mesh component. The other components
are not modified.
**:Spline:**
The selection is on the splines in the curve component. For each spline, it
will either be deleted entirely or not at all. The other components are not
modified.
**:Instance:**
The selection is on the top-level instances, and the entire instance is
removed if it is selected. If the input also contains realized geometry,
that will be unaffected.

**Mode**
The type of elements to be affected.
This only applies to the mesh component.

**:All:**
Vertices, edges, and faces in the selection will be deleted.
**:Only Edges & Faces:**
Vertices won't be deleted, even if they are in the selection.
**:Only Faces:**
Only faces in the selection will be deleted.

## Output

Section anchor. ^rst-6175341d89a1b2e1

**Geometry**
Standard geometry output.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/operations/delete_geometry.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/geometry/operations/delete_geometry.html)
