---
title: "Matrix SVD Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/utilities/matrix/matrix_svd.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/matrix/matrix_svd.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/matrix/matrix_svd.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Matrix Singular Value Decomposition (SVD)
Reference anchor: `bpy.types.FunctionNodeMatrixSVD`. ^rst-e538844c4ac8dc15

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/matrix/matrix_svd.rst#L3).

# Matrix SVD Node

Section anchor. ^rst-1a735abb729e63a2

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_FunctionNodeMatrixSVD.webp).
> Figure option: :align: right
> Figure option: :alt: Matrix SVD node.
The *Matrix SVD* node computes the 3D [singular value decomposition ](https://en.wikipedia.org/wiki/Singular_value_decomposition) of the input matrix. The SVD describes the matrix in
terms of a left and a right transformation `U` and `V` with a diagonal scaling matrix ``S` inbetween.

[inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/matrix/matrix_svd.rst)

Only the 3x3 part of the input matrix `M` is used, the translation part (4th column vector) is not used. The matrix
does not have to be a pure (affine) transformation, any input matrix can be decomposed.

The output matrices `U` and `V` consist only of rotations and reflections (+1 or -1 scaling). If the input matrix
`M` has a positive determinant then `U` and `V` are pure rotations. The scaling matrix `S` is described only
by the diagonal vector.

## Inputs

Section anchor. ^rst-fdc0005dfe786d91

**Matrix**
The matrix to decompose.

## Outputs

Section anchor. ^rst-617e68818cd89d9e

**U**
Left-hand transform.
**S**
Singular values.
**V**
Right-hand transform.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/matrix/matrix_svd.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/utilities/matrix/matrix_svd.html)
