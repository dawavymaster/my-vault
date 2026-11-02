---
title: "Geometry Principal Components Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/geometry/sample/geometry_principal_components.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/sample/geometry_principal_components.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/sample/geometry_principal_components.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Geometry Principal Components
# Geometry Principal Components Node

Section anchor. ^rst-6d3fde9ea5ed5f21

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodePrincipalComponents.webp).
> Figure option: :align: right
> Figure option: :alt: Geometry Principal Components node.
The *Geometry Principal Components* node performs a Principal Component Analysis (PCA)
on a field of positions.

PCA analyzes how the positions are distributed, finding the center of the
data along with the orthogonal axes that best describe its orientation and
shape. The resulting axes are ordered by how much the data varies along each
direction, from greatest to least.

This is useful for determining the dominant orientation of geometry,
aligning objects to point clouds, generating local coordinate systems,
or measuring the extent of a distribution.

## Inputs

Section anchor. ^rst-da0f922a9edd5595

**Geometry**
Geometry containing the points to analyze.

All geometry component types except volumes are supported.

**Position**
Position values used in the analysis.

## Outputs

Section anchor. ^rst-20bbde20235969a4

**Group Center**
Center of the analyzed group.

**Rotation**
Rotation whose local axes correspond to the principal axes of the data.

**Principal Components**
Variance of the data along each principal axis.

Larger values indicate greater spread along the corresponding axis.

### Principal Axes

Section anchor. ^rst-0bd56e7e92f5da5e

**Longest Axis**
Unit vector corresponding to the direction of greatest variance.

**Intermediate Axis**
Unit vector corresponding to the direction of intermediate variance.

Together with the other axes, it forms a right-handed orthogonal basis.

**Shortest Axis**
Unit vector corresponding to the direction of least variance.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/sample/geometry_principal_components.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/geometry/sample/geometry_principal_components.html)
