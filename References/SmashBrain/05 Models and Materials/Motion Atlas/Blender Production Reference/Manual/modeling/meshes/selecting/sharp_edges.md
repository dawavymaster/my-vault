---
title: "Select Sharp Edges"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/selecting/sharp_edges.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/selecting/sharp_edges.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/selecting/sharp_edges.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.ops.mesh.edges_select_sharp`. ^rst-909b47ead0f93472

# Select Sharp Edges

Section anchor. ^rst-0580e7b86d8cad13

**UI reference**
:Mode:      Edit Mode
:Menu:      **Select → Select Sharp Edges**
Adds edges at sharp corners to the selection.

**Note**
This operator does not deal with edges that were manually [marked as Sharp](../editing/edge/edge_data.md#^rst-c489de310315e868).
To select those, first select one Sharp edge by hand, then use
**Select → Select Similar → Sharpness** to add the others.

## Options

Section anchor. ^rst-4d27da80ca83ab36

**Sharpness**
The minimum angle for an edge between two faces to be considered sharp. The angle is measured between
the face normals, meaning that coplanar faces have an angle of 0° (not 180°) and sharp corners have
greater angles than dull ones (not smaller).

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/selecting/sharp_edges.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/selecting/sharp_edges.html)
