---
title: "Set Position Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/geometry/write/set_position.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/write/set_position.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/write/set_position.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Set Position
Reference anchor: `bpy.types.GeometryNodeSetPosition`. ^rst-546b45a87b6fb66f

# Set Position Node

Section anchor. ^rst-7c25f5d67ff9f423

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeSetPosition.webp).
> Figure option: :align: right
> Figure option: :alt: Set Position node.
The *Set Position* node controls the location of each point, the same way as controlling
the `position` attribute.
If the input geometry contains instances, this node will affect the location of the origin of each instance.

The input node for this data is the [Position Node](../read/position.md).

## Inputs

Section anchor. ^rst-eaf6780b0f39b54f

**Geometry**
Standard geometry input.

**Selection**
Whether or not to change the position of each point or instance.
True values mean the position will be changed, false values mean it will remain the same.

**Position**
The new position for selected elements. By default, this is the same as
if the [Position Node](../read/position.md) was connected,
meaning the node will do nothing.

**Offset**
An optional translation for each point. This is evaluated at the same time as the *Position* input,
meaning that fields evaluated for it will not reflect the changed position.

## Outputs

Section anchor. ^rst-0a9edfd3162e9a80

**Geometry**
Standard geometry output.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/write/set_position.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/geometry/write/set_position.html)
