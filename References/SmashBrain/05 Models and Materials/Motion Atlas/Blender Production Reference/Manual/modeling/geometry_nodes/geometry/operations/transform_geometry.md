---
title: "Transform Geometry Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/geometry/operations/transform_geometry.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/operations/transform_geometry.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/operations/transform_geometry.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Transform Geometry
Reference anchor: `bpy.types.GeometryNodeTransform`. ^rst-60761e7c0b83da1c

# Transform Geometry Node

Section anchor. ^rst-4490954f7997699a

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeTransform.webp).
> Figure option: :align: right
> Figure option: :alt: Transform Geometry node.
> Figure option: :width: 190px
The *Transform Geometry Node* allows you to move, rotate or scale the geometry.
The transformation is applied to the entire geometry, and not per element.
The [Set Position Node](../write/set_position.md) is used for moving
individual points of a geometry. For transforming instances individually, the instance
[translate](../../instances/translate_instances.md),
[rotate](../../instances/rotate_instances.md), or
[scale](../../instances/scale_instances.md) nodes can be used.

## Inputs

Section anchor. ^rst-45e3479462aab11c

**Geometry**
Standard geometry input.

**Mode**
How the transformation is specified.

- :Components: Provide separate inputs for location, rotation and scale.
- :Matrix: Use a transformation matrix.

**Translation**
Translation of the entire geometry in the local space of the modified object.

**Rotation**
Euler rotation in the local space of the modified object.

**Scale**
Scale for the geometry in the local space of the modified object.

**Transform**
A [Transformation Matrix](../../../../glossary/index.md#^rst-003544ab48d7fa44), available when using *Matrix* mode.

## Output

Section anchor. ^rst-9af832472b434265

**Geometry**
Standard geometry output.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/operations/transform_geometry.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/geometry/operations/transform_geometry.html)
