---
title: "Set ID Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/geometry/write/set_id.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/write/set_id.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/write/set_id.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Set ID
Reference anchor: `bpy.types.GeometryNodeSetID`. ^rst-ed2d752770fee322

# Set ID Node

Section anchor. ^rst-f7fcad32af3c6232

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeSetID.webp).
> Figure option: :align: right
> Figure option: :alt: Set ID node.
The *Set ID* node fills the `id` attribute on the input geometry. If the attribute does not
exist yet, it will be created with a default value of zero. The ID is also created by
the [Distribute Points on Faces](../../point/distribute_points_on_faces.md), and it is used in
the [Random Value Node](../../utilities/random_value.md) and other nodes if it exists.

The input node for this data is the [ID Node](../read/id.md).

## Inputs

Section anchor. ^rst-5a5f0c955a473853

**Geometry**
Standard geometry input.

**Selection**
Whether or not to change the value on each point or instance.
True values mean the value will be changed, false values mean the value will remain the same.

**ID**
The value for each element. By default, this input uses
the [index](../read/input_index.md), which is useful
when stable IDs are desired when deleting a dynamic number of instances.

## Outputs

Section anchor. ^rst-20bbde20235969a4

**Geometry**
Standard geometry output.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/write/set_id.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/geometry/write/set_id.html)
