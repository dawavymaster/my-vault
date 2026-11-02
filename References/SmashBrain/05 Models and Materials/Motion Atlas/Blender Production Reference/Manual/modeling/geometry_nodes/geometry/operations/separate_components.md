---
title: "Separate Components Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/geometry/operations/separate_components.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/operations/separate_components.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/operations/separate_components.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Separate Components
Reference anchor: `bpy.types.GeometryNodeSeparateComponents`. ^rst-b94a50c381163ea4

# Separate Components Node

Section anchor. ^rst-0a54e9fb08f7ba1e

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeSeparateComponents.webp).
> Figure option: :align: center
> Figure option: :alt: Separate Components node.
The *Separate Components* node splits a geometry into a separate output
for each type of data in the geometry.

## Inputs

Section anchor. ^rst-063e38d98d6ffe50

**Geometry**
Standard geometry input.

## Outputs

Section anchor. ^rst-3b09f5e4905115e1

**Mesh**
Mesh component of the input geometry.

**Curve**
Curve component of the input geometry.

**Point Cloud**
Point cloud component of the input geometry.

**Volume**
Volume component of the input geometry.

**Instances**
Instances component of the input geometry. Even if the instances contain geometry data with
one of the other types, all instances will be added to this output.
A [Realize Instances Node](../../instances/realize_instances.md) can be added to move the data from
geometry instances to their corresponding outputs.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/operations/separate_components.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/geometry/operations/separate_components.html)
