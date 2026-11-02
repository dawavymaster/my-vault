---
title: "Instances to Points Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/instances/instances_to_points.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/instances/instances_to_points.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/instances/instances_to_points.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Instances to Points
Reference anchor: `bpy.types.GeometryNodeInstancesToPoints`. ^rst-6504fe88675c5a67

# Instances to Points Node

Section anchor. ^rst-3ee6e2be8873a4d5

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeInstancesToPoints.webp).
> Figure option: :align: right
> Figure option: :alt: Instances to Points node.
The *Instances to Points* node generates points at the origins of top-level instances.
Attributes on the [instance domain](../attributes_reference.md#^rst-61216617675fb2cb) are moved to the point cloud points.

**Note**
Top-level instances are those that are owned by the node's input geometry.
Instances owned by other instances, i.e. nested instances, are not considered
by this node.

## Inputs

Section anchor. ^rst-45e3479462aab11c

**Instances**
Standard geometry input.

**Selection**
The instances used to generate points. True values mean a point is created for the instance,
false values mean the instance is skipped.

**Position**
Overrides the default position of generated point.

**Radius**
Controls the radius of the result points.

## Outputs

Section anchor. ^rst-0a9edfd3162e9a80

**Points**
Standard geometry output.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/instances/instances_to_points.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/instances/instances_to_points.html)
