---
title: "Triangles to Quads"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/editing/face/triangles_quads.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/face/triangles_quads.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/face/triangles_quads.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.ops.mesh.tris_convert_to_quads`. ^rst-e652b23212f7ada7

# Triangles to Quads

Section anchor. ^rst-a654fcf5427e9d8c

**UI reference**
:Mode:      Edit Mode
:Menu:      **Face → Triangles to Quads**
:Shortcut:  **Alt-J**
Merges adjacent triangles in the selection into quads. This is essentially the opposite of
[Triangulate Faces](triangulate_faces.md) and can be run on a complete mesh in one go.

The operator uses angle thresholds to prevent creating malformed quads,
meaning that some triangles may remain.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_face_triangles-quads_before.png).
Before converting triangles to quads.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_face_triangles-quads_after.png).
After converting.

## Options

Section anchor. ^rst-5f809b08bcb61de5

**Max Face Angle**
The maximum allowed angle between triangle normals (that is, coplanar triangles are considered to have an
angle of 0°, not 180°). Triangle pairs that exceed this limit will not be merged.
**Max Shape Angle**
The maximum tolerance for non-rectangular quads. If this is set to 0°, only triangles that form a quad
with perfect 90° corners will be merged. If set to 40°, corners between 50° and 130° are allowed, and so on.
**Topology Influence**
How much to prefer creating new quads that match the topology of existing quads.

**Tip**
For best results, set Topology Influence between 100-130% and Max Angle to 180°.
Lower values may leave behind parallelograms and triangles, while higher values may cause errors.
**Compare UVs**
Don't merge triangles that are disjoint in any UV map.
**Compare Color Attributes**
Don't merge triangles that, for any [Color Attribute](../../properties/object_data.md#^rst-904ff75ba84da61f), have different colors at their shared edge.
**Compare Seam**
Don't dissolve edges that are marked as [UV Seams](../../uv/unwrapping/seams.md).
**Compare Sharp**
Don't dissolve edges that are marked as [Sharp](../edge/edge_data.md#^rst-c489de310315e868).
**Compare Materials**
Don't merge triangles that have different materials.
**Deselect Joined**
Deselect the triangles that were successfully merged into quads.
Useful for identifying the remaining triangles that still need to be converted.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/face/triangles_quads.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/editing/face/triangles_quads.html)
