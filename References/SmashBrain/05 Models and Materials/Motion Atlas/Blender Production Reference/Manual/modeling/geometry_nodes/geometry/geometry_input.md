---
title: "Geometry Input Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/geometry/geometry_input.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/geometry_input.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/geometry_input.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Geometry Input
# Geometry Input Node

Section anchor. ^rst-780418faa43502bf

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeGeometryInput.webp).
> Figure option: :align: right
> Figure option: :alt: Geometry Input node.
The *Geometry Input* node provides geometry from an external object, collection,
or input connection to be used inside a node group.
It is useful for referencing other geometry data or injecting custom geometry
into a procedural setup.

## Inputs

Section anchor. ^rst-b5966dcc54711a53

**Geometry**
The geometry input to the node group, used when the node is connected to another geometry socket.

**Input Type**
Determines the source type of the geometry.

- :Object: Uses a single object as the geometry source.
- :Collection: Uses all objects within a collection as the geometry source.

**Object / Collection**
Specifies the object or collection to use as the geometry input, depending on the selected *Input Type*.

**Relative Space**
When enabled, the input geometry is transformed relative to the modifier or main geometry's local space,
rather than using its original world-space transform.

**As Instance**
When enabled, the geometry is added as an instance instead of being merged into the main geometry.
Some operations require realized (non-instance) geometry, so use this option accordingly.

**Replace Original**
  - When enabled, the incoming geometry is replaced by the selected input geometry.
  - When disabled, the input geometry is added alongside the existing one.

## Outputs

Section anchor. ^rst-6d41f437e423d226

**Geometry**
The resulting geometry from the selected object, collection, or input connection.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/geometry_input.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/geometry/geometry_input.html)
