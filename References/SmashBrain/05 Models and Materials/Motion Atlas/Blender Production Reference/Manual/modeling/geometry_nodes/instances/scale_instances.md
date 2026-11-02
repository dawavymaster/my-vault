---
title: "Scale Instances Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/instances/scale_instances.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/instances/scale_instances.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/instances/scale_instances.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Scale Instances
Reference anchor: `bpy.types.GeometryNodeScaleInstances`. ^rst-28cdb8ea014f8431

# Scale Instances Node

Section anchor. ^rst-a0fd786a8d9173c5

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeScaleInstances.webp).
> Figure option: :align: right
> Figure option: :alt: Scale Instances node.
The *Scale Instances* node scales geometry instances in local or global space.

The [Instances](../instances.md) page contains more information about geometry instances.

## Inputs

Section anchor. ^rst-b5966dcc54711a53

**Instances**
Standard geometry input.

**Selection**
Boolean field used to determine if an instance will be scaled.

**Scale**
The scale factor to apply to the instance's transform on each axis.

**Center**
The position from which the instance origins are scaled. Each instance will move away from this location.
When the *Local Space* input is enabled, this location is relative to the initial transform
of each instance.

**Local Space**
If enabled, the instances are scaled in local space. In other words,
they are scaled in the directions the described by the initial transform of each instance.
When the input is disabled, the *Center* and *Scale* inputs are specified in
the local space of the modifier object.

## Outputs

Section anchor. ^rst-6f890506f1209385

**Instances**
Standard geometry output.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/instances/scale_instances.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/instances/scale_instances.html)
