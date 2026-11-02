---
title: "3D to Screen Space Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/utilities/vector/3d_to_screen_space.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/vector/3d_to_screen_space.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/vector/3d_to_screen_space.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; 3D to Screen Space
> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/vector/3d_to_screen_space.rst#L2).

# 3D to Screen Space Node

Section anchor. ^rst-398013a391777acd

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNode3dToScreenSpace.webp).
> Figure option: :align: right
> Figure option: :alt: 3D to Screen Space node.
The *3D to Screen Space* node transforms 3D positions into normalized screen
coordinates relative to a camera.

The output coordinates are normalized such that [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/vector/3d_to_screen_space.rst) corresponds to the
bottom-left corner of the camera view and [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/vector/3d_to_screen_space.rst) corresponds to the
top-right corner. Values outside this range represent positions outside the
camera frame.

## Inputs

Section anchor. ^rst-4625dd8b214bedbb

**Vector**
Position to transform into screen space.

**Camera**
Camera used for the transformation.

**Clamp Depth**
Clamp the output depth to the camera's clipping range.

## Outputs

Section anchor. ^rst-617e68818cd89d9e

**Normalized**
Normalized screen-space coordinates.

**Depth**
Distance of the input position from the camera.

Values outside the camera's clipping range are only returned when
*Clamp Depth* is disabled.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/vector/3d_to_screen_space.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/utilities/vector/3d_to_screen_space.html)
