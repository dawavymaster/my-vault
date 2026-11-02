---
title: "Rotate Euler Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/utilities/deprecated/rotate_euler.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/deprecated/rotate_euler.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/deprecated/rotate_euler.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Rotate Euler
Reference anchor: `bpy.types.FunctionNodeRotateEuler`. ^rst-8b442d806277a834

# Rotate Euler Node

Section anchor. ^rst-d836b3936795958c

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_FunctionNodeRotateEuler.webp).
> Figure option: :align: right
> Figure option: :alt: Rotate Euler node.
The *Rotate Euler* node rotates an Euler rotation.

**Important**
This node is deprecated, use the [Rotate Rotation Node](../rotation/rotate_rotation.md) instead.

## Inputs

Section anchor. ^rst-eaf6780b0f39b54f

**Rotation**
The [Euler](../../../../glossary/index.md#^rst-494d7d2b51944dab) rotation to rotate.

**Rotate By**
Specifies how much an Euler rotation is rotated. This input is only available
when the rotation type is set to *Euler*.

**Axis**
The axis to rotate around. This input is only available when the rotation type is set to *Axis Angle*.

**Angle**
The angle to rotate by around the specified axis. This input is only available
when the rotation type is set to *Axis Angle*.

## Properties

Section anchor. ^rst-532d9d798f62bf99

**Rotation Type**
- :Axis Angle: Use separate axis and angle inputs to control the rotation.
- :Euler: Use an Euler input to control the rotation.

**Space**
- :Object: Rotate an Euler rotation in the evaluated object's space.
- :Local: Rotate an Euler rotation in local space.

## Outputs

Section anchor. ^rst-44e71bb7d40a89ed

**Rotation**
The rotated Euler rotation.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/deprecated/rotate_euler.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/utilities/deprecated/rotate_euler.html)
