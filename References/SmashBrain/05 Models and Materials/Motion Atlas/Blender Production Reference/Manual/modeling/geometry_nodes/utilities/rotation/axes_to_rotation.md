---
title: "Axes to Rotation Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/utilities/rotation/axes_to_rotation.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/rotation/axes_to_rotation.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/rotation/axes_to_rotation.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Axis to Rotation
Reference anchor: `bpy.types.FunctionNodeAxesToRotation`. ^rst-5c6b3686679c0849

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/rotation/axes_to_rotation.rst#L3).

# Axes to Rotation Node

Section anchor. ^rst-6f80044299f8fb73

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_FunctionNodeAxesToRotation.webp).
> Figure option: :align: right
> Figure option: :alt: Axis to Rotation node.
Creates a rotation based on two axis directions.

**Tip**
In many cases, these directions are a normal and tangent on a mesh or curve.

## Inputs

Section anchor. ^rst-5a5f0c955a473853

**Primary Axis**
The desired direction of the primary axis.

**Secondary Axis**
The desired direction of the secondary axis. Ideally, this is orthogonal to the primary direction.

## Properties

Section anchor. ^rst-cc94cb0e8a22d7be

**Primary Axis**
The axis (X, Y or Z) that should be aligned exactly to the primary direction.

**Secondary Axis**
The axis that should be aligned as closely as possible to the secondary direction.

## Outputs

Section anchor. ^rst-e1c65d5e7fad5950

**Rotation**
The rotation that results in the given axes being aligned to the given directions.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/rotation/axes_to_rotation.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/utilities/rotation/axes_to_rotation.html)
