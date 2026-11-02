---
title: "Smooth Geometry Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/geometry/operations/smooth_geometry.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/operations/smooth_geometry.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/operations/smooth_geometry.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Smooth Geometry
# Smooth Geometry Node

Section anchor. ^rst-ea3826c42a02b1fb

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeSmoothGeometry.webp).
> Figure option: :align: right
> Figure option: :alt: Smooth Geometry node.
The *Smooth Geometry* node smooths connected parts of a geometry by averaging the positions
of neighboring elements. It can be used to reduce surface irregularities or create a
softened, more organic appearance without significantly altering the overall shape.

## Inputs

Section anchor. ^rst-063e38d98d6ffe50

**Geometry**
The input geometry to be smoothed.

**Selection**
Controls which elements are affected by the smoothing operation.
Unselected elements remain unchanged.

**Iterations**
The number of smoothing steps to perform.
Higher values result in a stronger smoothing effect.

**Weight**
Relative mix weight of neighboring elements.
Determines how strongly each element is influenced by the positions of its neighbors.

## Outputs

Section anchor. ^rst-dd786ff9a6986d41

**Geometry**
The resulting smoothed geometry.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/operations/smooth_geometry.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/geometry/operations/smooth_geometry.html)
