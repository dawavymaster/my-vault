---
title: "Normal Selection Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/geometry/selection/normal_selection.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/selection/normal_selection.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/selection/normal_selection.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Normal Selection
# Normal Selection Node

Section anchor. ^rst-dcffb05fb4b62f55

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeNormalSelection.webp).
> Figure option: :align: right
> Figure option: :alt: Normal Selection node.
The *Normal Selection* node creates a selection of elements whose normals point
in a specified direction within a given angular threshold.
It is useful for selecting geometry that faces a certain way, such as upward-facing
surfaces, walls, or elements oriented toward a light or camera.

## Inputs

Section anchor. ^rst-b5966dcc54711a53

**Direction**
A vector that defines the reference direction to compare against the element normals.
The direction should typically be normalized.

**Threshold**
The maximum angular difference between the element normal and the given direction
for the element to be included in the selection.

## Outputs

Section anchor. ^rst-ed94acd5cb431203

**Selection**
A boolean field indicating which elements have normals pointing
within the given angular threshold of the specified direction.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/selection/normal_selection.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/geometry/selection/normal_selection.html)
