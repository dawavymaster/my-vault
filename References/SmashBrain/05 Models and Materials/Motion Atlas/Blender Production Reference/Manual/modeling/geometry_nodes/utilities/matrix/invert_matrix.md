---
title: "Invert Matrix Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/utilities/matrix/invert_matrix.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/matrix/invert_matrix.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/matrix/invert_matrix.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Invert Matrix
Reference anchor: `bpy.types.FunctionNodeInvertMatrix`. ^rst-00b352a066aeabbd

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/matrix/invert_matrix.rst#L3).

# Invert Matrix Node

Section anchor. ^rst-5da15eb26759e219

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_FunctionNodeInvertMatrix.webp).
> Figure option: :align: right
> Figure option: :alt: Invert Matrix node.
Returns the [inverse ](https://mathworld.wolfram.com/MatrixInverse.html) of the given matrix.

## Inputs

Section anchor. ^rst-063e38d98d6ffe50

**Matrix**
The matrix to invert.

## Outputs

Section anchor. ^rst-3b09f5e4905115e1

**Matrix**
The inverted matrix.
**Invertible**
Returns whether the matrix could be inverted.
This can be false when a transformation matrix has a scale of zero, for example.
See [Invertible matrix ](https://en.wikipedia.org/wiki/Invertible_matrix) for more information.

**Important**
When a matrix is not invertible, the [identity matrix ](https://en.wikipedia.org/wiki/Identity_matrix)
is returned.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/matrix/invert_matrix.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/utilities/matrix/invert_matrix.html)
