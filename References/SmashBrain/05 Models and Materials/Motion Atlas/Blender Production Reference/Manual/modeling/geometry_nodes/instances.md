---
title: "Instances"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/instances.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/instances.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/instances.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Instances
# Instances

Section anchor. ^rst-1bcdda3d0a96554f

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_geometry-nodes_instances.png).
> Figure option: :align: center
The three types of instances.

In addition to storing real data like a mesh or a curve, objects can store instances,
which themselves can reference more geometry, an object, or a collection. The purpose
of instancing is to allow duplicating geometry and storing it in an object, without duplicating
the actual data. This optimization allows render engines like [Cycles](../../render/cycles/index.md)
to handle the same geometry data in many different locations better than when the data is duplicated.

Each instance keeps track of which geometry it corresponds to
and how the instance is transformed compared to it's source geometry.
Instances can also store the `id` attribute,
which is used to correct motion blur when instances move in an animation.

Instances can be created with geometry nodes using the [Instance on Points Node](instances/instance_on_points.md).

**Warning**
Currently instancing from geometry nodes cannot be mixed with instancing from the
[Instancing](../../scene_layout/object/properties/instancing/index.md) panel in the property editor.

Reference anchor: `geometry-nodes_nested-instancing`. ^rst-a31d70c082d89af0

## Nested Instancing

Section anchor. ^rst-ea96b0612b21a1d0

Since instances can store a geometry, and a geometry can contain instances, nested instancing is possible.
In other words, it is possible to instance an instance, or even a collection of instances.
For example, by default, the [Instance on Points Node](instances/instance_on_points.md) will create
nested instances by instancing instances on the points of real geometry.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_geometry-nodes_instances-nested.png).
> Figure option: :align: center
A node group that creates nested instancing by chaining
[Instance on Points](instances/instance_on_points.md) nodes.

Here, nested instancing is used to distribute geometry that contains both a mesh
and instances. The output geometry contains a "real" mesh and a group of instances.
Each instance contains a sphere mesh and many instances of a cone geometry.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_geometry-nodes_instances-nested-tree.png).
> Figure option: :align: center
> Figure option: :width: 50%
The tree of instanced geometry for the example above.

What makes this method helpful is the output geometry only contains three unique meshes:
the plane, the sphere, and the cone. This would make the performance much better if the meshes
were more complicated.

**Warning**
Only eight levels of nested instancing are supported for rendering and viewing in the viewport.
Though deeper trees of instances can be made inside geometry nodes, they must be realized at the
end of the node tree.

## Realizing Instances

Section anchor. ^rst-572ffd437b61f51f

The term "realizing" instances refers to converting the instances into unique geometry.
When instances are realized they will take up more memory and manipulation to geometry
will have to be processed individually rather than once per instancing geometry.

To realize instance use the [Realize Instances Node](instances/realize_instances.md).

Reference anchor: `geometry-nodes_instance-processing`. ^rst-c465dec5e91f9751

## Instance Processing

Section anchor. ^rst-d7e08e3f8ad3ee7e

Almost all nodes that process geometry do so by processing each unique
geometry separately rather than realized geometry. For example,
if a [Subdivision Surface Node](mesh/operations/subdivision_surface.md) was placed at
the end of the example above, it would only have to subdivide three meshes,
rather than each instance of a mesh. Another important example is processing with
the output of the [String to Curves Node](utilities/text/string_to_curves.md),
where each unique character only has to be processed once.

This method can improve performance a lot, but it means that the result of an operation
will be the same for every instance of a certain geometry. In order to have unique results
for every instance, the [Realize Instances Node](instances/realize_instances.md)
node can be used.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/instances.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/instances.html)
