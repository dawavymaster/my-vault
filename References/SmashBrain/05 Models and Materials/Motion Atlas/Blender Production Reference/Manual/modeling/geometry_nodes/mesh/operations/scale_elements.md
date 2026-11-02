---
title: "Scale Elements Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/mesh/operations/scale_elements.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/operations/scale_elements.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/operations/scale_elements.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Scale Elements
Reference anchor: `bpy.types.GeometryNodeScaleElements`. ^rst-4f3e8c2a4f3e340f

# Scale Elements Node

Section anchor. ^rst-f0ca1b4244d4f7e6

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeScaleElements.webp).
> Figure option: :align: right
> Figure option: :alt: Scale Elements node.
Scales the selected faces or edges, letting you specify a scaling factor and pivot point for each one.
Connected faces/edges are scaled together using their average factor and pivot point.

## Inputs

Section anchor. ^rst-063e38d98d6ffe50

**Geometry**
Standard geometry input.

**Selection**
Boolean field indicating which elements to scale.

**Scale**
The scaling factor for each element.

**Center**
The pivot point for each element.

**Axis **Single Axis Mode Only****
Axis along which to scale each element. This vector is normalized internally, so the length does not matter.

**Scale Mode**
- :Uniform: Scale elements by the same factor in every direction.
- :Single Axis: Scale elements in a single direction defined by the *Axis* input.

## Properties

Section anchor. ^rst-a33b34c065249ebd

**Domain**
The element type to transform.

- :Face: Scale faces.
- :Edge: Scale edges.

## Output

Section anchor. ^rst-b8c34c326f87f2b3

**Geometry**
Standard geometry output.

## Examples

Section anchor. ^rst-4eda928374da40ce

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_geometry-nodes_flip-faces_extrude.png).
> Figure option: :align: right
The node is useful when combined with the [Extrude Mesh Node](extrude_mesh.md),
especially in *Individual* mode where connected faces aren't extruded together.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/operations/scale_elements.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/mesh/operations/scale_elements.html)
