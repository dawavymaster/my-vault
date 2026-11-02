---
title: "Extrude Mesh Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/mesh/operations/extrude_mesh.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/operations/extrude_mesh.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/operations/extrude_mesh.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Extrude Mesh
Reference anchor: `bpy.types.GeometryNodeExtrudeMesh`. ^rst-b51f0478b097a38a

# Extrude Mesh Node

Section anchor. ^rst-3fb6f077ec0eefd4

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeExtrudeMesh.webp).
> Figure option: :align: right
> Figure option: :alt: Extrude Mesh node.
The *Extrude Mesh Node* generates new edges or faces on the selected geometry elements
and moves them by a certain offset.

The operations are similar to the [extrude tools](../../../meshes/editing/mesh/extrude.md)
in mesh edit mode, though there are some differences. Most importantly, the node never keeps the back-faces
of the extrusion in place, they are always removed. Attribute propagation rules may also be different.

## Inputs

Section anchor. ^rst-5a5f0c955a473853

**Mesh**
Standard geometry input.

**Selection**
A boolean field indicating which elements should be extruded.

**Offset**
The translation vector for each extruded element. By default, this is the element's
[normal](../../geometry/read/normal.md).

**Tip**
If all the elements are extruded in the same direction, you may be able to improve performance
by connecting a [Vector Node](../../input/constant/vector.md) to this input,
thereby skipping the normal calculation.

**Offset Scale**
Scaling factor for the above translation vector.

**Individual **Face Mode Only****
Whether to extrude each face individually rather than extruding connected groups of faces together.

## Properties

Section anchor. ^rst-92d55eba732acce3

**Mode**
**:Vertices:**
Attaches a new freestanding edge to each selected vertex.

**:Edges:**
Attaches a new quad face to each selected edges. Vertices shared by the
original selected edges are also shared in the duplicated edges.

**Note**
Depending on the situation, the normals of the new faces may be arbitrary. If the selected
edges each have only one connected face, then the node can pick a consistent orientation for the
new faces, but if there is more than one connected face, or no connected faces, the normals
may have to be adjusted afterwards.

**:Faces:**
Extrudes contiguous regions of selected faces, or each selected face individually,
depending on the *Individual* boolean input.

When the *Individual* input is false, the node will find regions of connected faces and generate
new "side" faces on the boundaries of those regions. Any vertices, edges or faces on the *inside*
of the regions simply are moved, not duplicated. If the whole mesh is selected and it is already
a [Manifold](../../../../glossary/index.md#^rst-5d2b8ff9ecb7bb92) shape, then the result will just be that the whole mesh gets resized.

## Output

Section anchor. ^rst-a2eb3ef557abd572

**Mesh**
Standard geometry output.

**Top**
A boolean field indicating the "top" elements in the extrusion. In *Vertex* mode, these are the new vertices;
in *Edge* mode, the new edges; and in *Face* mode, the moved faces.

**Side**
A boolean field indicating the "side" elements in the extrusion. In *Vertex* mode, these are the new edges;
in *Edge* mode, the new faces; and in *Face* mode, too, the newly generated faces (as opposed to the moved ones).

## Examples

Section anchor. ^rst-76717f66ba512040

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_geometry-nodes_extrude-mesh_sphere-materials.png).
> Figure option: :align: center
Here, the selection outputs are used to set materials on certain faces of the mesh.
A [Random Value Node](../../utilities/random_value.md) is used to limit the
extrusion to a random set of faces.

## Attribute Propagation

Section anchor. ^rst-4a0779d5f3ae593a

Attributes are transferred to the new elements with specific rules.
An attribute will never change domains on the resulting mesh.
The `id` attribute does not have any special handling.

Generally boolean attributes are propagated with "or", meaning any connected
"true" value that is mixed in for other types will cause the new value
to be "true" as well.

The following sections describe:

### Vertex Mode

Section anchor. ^rst-2c3ac4ac50dea36a

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_geometry-nodes_extrude-mesh_attributes-vertex-new-edges.png).
> Figure option: :align: center
> Figure option: :width: 400px
The new edges created in vertex mode use the average value of all connected edges.

- New **vertices** have copied values from their original vertices.
- New **edges** have the average value of any connected original edges.
For boolean attributes, edges are selected if any connected edges were selected.

### Edge Mode

Section anchor. ^rst-5adb9567f86da72f

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_geometry-nodes_extrude-mesh_attributes-edge-connecting-edges.png).
> Figure option: :align: center
> Figure option: :width: 400px
Attribute propagation for new connecting edges (the vertical yellow edge).
The final value is a mix of the values from the two middle blue edges.
The darker maroon edges lower on the image are not used.

- New **vertices** have copied values from their original vertices.
- Vertical connecting **edges** get the average value
from any connected extruded edges. For booleans, the edges are selected if any connected extruded
edges were selected. (*Propagation rules are shown in the figure above*.)
- Horizontal duplicate **edges** have copied values from their original edges.
- New **faces** get the average values of all faces connected to the selected edge.
For booleans, faces are selected if any connected original faces were selected.
- New **face corners** get the averaged value of corresponding corners in all faces connected to selected edges.
For booleans, corners are selected if one of those corners are selected.

### Face Mode

Section anchor. ^rst-0de92d28ce84e55e

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_geometry-nodes_extrude-mesh_attributes-face-connecting-edges.png).
> Figure option: :align: center
> Figure option: :width: 400px
Attribute propagation for new connecting edges (the vertical yellow edge).
The final value is a mix of the values from the two middle blue edges.
The values from the darker maroon edges between unselected faces and
on top of the extruded region are not used.

- New **vertices** have copied values from their original vertices.
- Vertical connecting **edges** get the average value from any connected extruded edges,
not including the edges "on top" of extruded regions. For booleans,
the edges are selected if any of those connected edges were selected.
(*Propagation rules are shown in the figure above*.)
- Horizontal duplicate **edges** have copied values from their original edges.
- New **faces** have copied values from the corresponding extruded faces.
- New **face corners** have copied values from the corresponding corners of extruded faces.

### Individual Face Mode

Section anchor. ^rst-b12f21ff3cb1a31b

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_geometry-nodes_extrude-mesh_attributes-face-individual-connecting-edges.png).
> Figure option: :align: center
> Figure option: :width: 400px
Attribute propagation for new connecting edge. Each edge uses the average values of the two neighboring
edges on its extruded face.

- New **vertices** have copied values from their original vertices.
- Vertical connecting **edges** get the average value of the two neighboring edges on each extruded face.
For booleans, the edges are selected when at least one neighbor on the extruded face was selected.
- Horizontal duplicate **edges** have copied values from their original edges.
- New side **faces** have copied values from their corresponding selected face.
- New **face corners** have copied values from the corresponding corners of selected faces.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/operations/extrude_mesh.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/mesh/operations/extrude_mesh.html)
