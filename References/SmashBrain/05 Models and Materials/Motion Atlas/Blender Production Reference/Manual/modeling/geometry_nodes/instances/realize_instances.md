---
title: "Realize Instances Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/instances/realize_instances.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/instances/realize_instances.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/instances/realize_instances.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Realize Instances
Reference anchor: `bpy.types.GeometryNodeRealizeInstances`. ^rst-da4e7c16107b8af8

# Realize Instances Node

Section anchor. ^rst-bcf636266eb9ef87

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeRealizeInstances.webp).
> Figure option: :align: right
> Figure option: :alt: Realize Instances node.
The *Realize Instances* node makes any instances (efficient duplicates of the same geometry)
into real geometry data. This makes it possible to affect each instance individually,
whereas without this node, the exact same changes are applied to every instance of
the same geometry. However, performance can become much worse when the input
contains many instances of complex geometry, which is a fundamental limitation
when procedurally processing geometry.

**Note**
If the input contains multiple volume instances, only the first volume component is moved to the output.

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/instances/realize_instances.rst#L24).

## Attributes

Section anchor. ^rst-600dbdd703598249

When merging attributes from multiple geometry inputs, the highest complexity data type is chosen
for the output attribute. For example, if a `weight` attribute is a Boolean on one geometry input
and a vector on another, the `weight` attribute on the output geometry will use the vector data type.

Named and anonymous attributes are propagated from the [instance domain](../attributes_reference.md#^rst-61216617675fb2cb)
to the realized geometry. If an attribute exists both on the base geometry and on an instance,
the attribute values from the base geometry take precedence.

**Note**
- The `id` attribute receives special handling to prevent duplicate values. `id` values or indices
of each instance are combined with `id` values from the geometry data points.
- Vertex groups are preserved when realizing instances or joining geometries.
If the domain and type propagation rules above result with the vertex domain and float type,
then an attribute will be a vertex group on the output mesh.

### Indices of Instanced Geometries

Section anchor. ^rst-104bfa30ec383aa9

When merging multiple geometry inputs that contain instances of geometries, The indices of the instanced
geometries may be reordered when merging. This means that while the order of the indices of the instances
are guaranteed to be the same as before merging, the order of the indices of the geometries that are
being instanced may be different than before merging.

The same behavior applies to material indices.

## Inputs

Section anchor. ^rst-b5656095d4cfd369

**Geometry**
Standard geometry input.
**Selection**
Which top-level instances to realize.
**Realize All**
Realize all levels of nested instances for each top-level instances
(overrides the value of the *Depth* input).
**Depth**
Number of levels of nested instances to realize for each top-level instance.

## Outputs

Section anchor. ^rst-df9742ad447e772f

**Geometry**
Standard geometry output.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/instances/realize_instances.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/instances/realize_instances.html)
