---
title: "Sort Elements Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/geometry/operations/sort_elements.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/operations/sort_elements.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/operations/sort_elements.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Sort Elements
Reference anchor: `bpy.types.GeometryNodeSortElements`. ^rst-9e41c92c4953bfec

# Sort Elements Node

Section anchor. ^rst-9f758027f09a4e43

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeSortElements.webp).
> Figure option: :align: right
> Figure option: :alt: Sort Elements node.
The *Sort Elements* node rearranges geometry elements by changing their indices.

## Inputs

Section anchor. ^rst-2ed1e4a9e04347c9

**Geometry**
Standard geometry input.

**Selection**
The selection of elements to sort, if left blank, all elements are sorted.
Non-selected elements will keep their current indices.

**Group ID**
Elements with the same group ID are sorted together.
If the connected socket is not a field, this socket has no effect.

**Sort Weight**
The sorted values used to do the reordering.
If the connected socket is not a field, this socket has no effect.

## Properties

Section anchor. ^rst-5507724d085b0e7d

**Domain**
The domain on which the selection and group ID fields are evaluated.

**:Point:**
The fields are evaluated on points, control points, and vertices.
**:Edge:**
The fields are evaluated on the edges of the mesh component.
**:Faces:**
The fields are evaluated on the faces of the mesh component.
**:Spline:**
The fields are evaluated on the splines in the curve component.
**:Instance:**
The fields are evaluated on the top-level instances. Realized instances are ignored.

## Outputs

Section anchor. ^rst-43e488fb80f063ff

**Geometry**
Standard geometry output.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/operations/sort_elements.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/geometry/operations/sort_elements.html)
