---
title: "Align Euler to Vector Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/utilities/deprecated/align_euler_to_vector.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/deprecated/align_euler_to_vector.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/deprecated/align_euler_to_vector.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Align Euler to Vector
Reference anchor: `bpy.types.FunctionNodeAlignEulerToVector`. ^rst-1955f53341984ed7

# Align Euler to Vector Node

Section anchor. ^rst-86f01a00f675f032

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_FunctionNodeAlignEulerToVector.webp).
> Figure option: :align: center
> Figure option: :alt: Align Euler to Vector node.
The *Align Euler to Vector* node rotates an Euler rotation into the given direction.

**Important**
This node is deprecated, use the [Align Rotation to Vector Node](../rotation/align_rotation_to_vector.md)
instead.

## Inputs

Section anchor. ^rst-5a5f0c955a473853

**Rotation**
The [Euler](../../../../glossary/index.md#^rst-494d7d2b51944dab) rotation to align.

**Important**
This input has to be a rotation input. Be careful not to connect a direction vector
like the [normal](../../geometry/read/normal.md).

**Factor**
Determines how much the points are rotated towards the vector.
Zero effectively disables the node and one means that the points are aligned with the vector perfectly.

**Vector**
The direction vector that points should be rotated to.
The vector is in the local space of the object that is being modified.
When it is all zeros for a point, it is not rotated at all.

## Properties

Section anchor. ^rst-8e55d1832ac1644c

**Axis**
Local axis of the object that is to be rotated towards the vector input.

**Pivot**
The local axis to rotate around.

**:Auto:**
The best rotation angle is computed automatically.
This minimizes the angle of rotation.
**:X, Y, Z:**
Rotate around a specific local axis.

## Outputs

Section anchor. ^rst-7bb5cd4d1df8b1e3

**Rotation**
The rotated Euler rotation.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/deprecated/align_euler_to_vector.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/utilities/deprecated/align_euler_to_vector.html)
