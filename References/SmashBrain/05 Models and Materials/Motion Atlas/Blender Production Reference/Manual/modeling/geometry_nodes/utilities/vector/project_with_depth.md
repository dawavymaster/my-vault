---
title: "Project with Depth Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/utilities/vector/project_with_depth.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/vector/project_with_depth.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/vector/project_with_depth.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Project with Depth
> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/vector/project_with_depth.rst#L2).

# Project with Depth Node

Section anchor. ^rst-7d14e8c71348f00f

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeProjectWithDepth.webp).
> Figure option: :align: right
> Figure option: :alt: Project with Depth node.
The *Project with Depth* node reconstructs a 3D position from normalized
screen coordinates and a depth value using the given transform and projection
matrices.

This is a lower-level version of the [Screen Space to 3D](screen_space_to_3d.md)
node that operates directly on projection data instead of a camera object.

## Inputs

Section anchor. ^rst-5a5f0c955a473853

**Normalized**
Normalized screen-space coordinates.

A value of [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/vector/project_with_depth.rst) corresponds to the bottom-left corner of the
projected view and [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/vector/project_with_depth.rst) corresponds to the top-right corner.

**Depth**
Depth of the point relative to the projection.

**Projection**
Projection matrix used to reconstruct the position.

**Transform**
Transformation matrix applied after reconstructing the position.

**Clip Start**
Near clipping distance used by the projection.

**Clip End**
Far clipping distance used by the projection.

## Outputs

Section anchor. ^rst-6d41f437e423d226

**Vector**
Reconstructed 3D position.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/vector/project_with_depth.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/utilities/vector/project_with_depth.html)
