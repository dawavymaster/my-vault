---
title: "Instance Rotation Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/instances/instance_rotation.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/instances/instance_rotation.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/instances/instance_rotation.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Instance Rotation
Reference anchor: `bpy.types.GeometryNodeInputInstanceRotation`. ^rst-15df24aad4cb0323

# Instance Rotation Node

Section anchor. ^rst-bdc4394e24a62716

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeInputInstanceRotation.webp).
> Figure option: :align: right
> Figure option: :alt: Instance Rotation node.
The *Instance Rotation* outputs the XYZ [Euler](../../../glossary/index.md#^rst-494d7d2b51944dab) rotation of each top-level instance in the
local space of the modifier object.

The [Instances](../instances.md) page contains more information about geometry instances.

**Note**
Though rotations are often displayed in units of degrees in the spreadsheet or node editor,
they are stored internally in radians, so this node outputs radians.

## Inputs

Section anchor. ^rst-45e3479462aab11c

This node has no inputs.

## Outputs

Section anchor. ^rst-0bd61353978ea2af

**Rotation**
Vector that indicates the rotation of each top-level instance in radians.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/instances/instance_rotation.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/instances/instance_rotation.html)
