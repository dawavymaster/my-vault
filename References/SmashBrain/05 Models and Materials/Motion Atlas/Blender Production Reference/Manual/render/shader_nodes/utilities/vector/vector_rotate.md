---
title: "Vector Rotate Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/shader_nodes/utilities/vector/vector_rotate.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/utilities/vector/vector_rotate.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/utilities/vector/vector_rotate.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.types.ShaderNodeVectorRotate`. ^rst-30dd4f0b8c414b8b

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/utilities/vector/vector_rotate.rst#L3).

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/utilities/vector/vector_rotate.rst#L4).

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/utilities/vector/vector_rotate.rst#L5).

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/utilities/vector/vector_rotate.rst#L6).

# Vector Rotate Node

Section anchor. ^rst-3833f4c36f47ec04

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_ShaderNodeVectorRotate.png).
> Figure option: :align: center
> Figure option: :alt: Vector Rotate Node.
The *Vector Rotate Node* provides the ability to rotate a vector around a pivot point (*Center*).

## Inputs

Section anchor. ^rst-eaf6780b0f39b54f

**Vector**
Vector to be rotated.

**Center**
Point to rotate around.

**Axis**
Axis to rotate around.

**Angle**
Angle to rotate the input vector by.

**Rotation**
When *Type* is set to *Euler*, rotate the input vector
by these angles around the X, Y, then Z axes in that order.

## Properties

Section anchor. ^rst-a33b34c065249ebd

**Type**
The type of angle input.

**:X/Y/Z Axis:**
Rotates the vector around the defined axis and
the amount of rotation is defined by the *Angle* input.
**:Axis Angle:**
Rotates the vector around an arbitrary axis defined by the *Axis* input vector.
The amount of rotation is defined by the *Angle* input.
**:Euler:**
Rotates the vector about a center point defined by the *Center* input vector.
The amount of rotation on each axis is defined by the *Rotation* input vector.
**Invert**
Inverts the rotation angle.

## Outputs

Section anchor. ^rst-1fbbc8b2726be195

**Vector**
The rotated vector.

## Examples

Section anchor. ^rst-ec1e3ef72bbd84bf

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_vector_vector-rotate_example.png).
> Figure option: :align: right
Vector Rotate node example.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/utilities/vector/vector_rotate.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/shader_nodes/utilities/vector/vector_rotate.html)
