---
title: "Intersect (Boolean)"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/editing/face/intersect_boolean.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/face/intersect_boolean.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/face/intersect_boolean.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.ops.mesh.intersect_boolean`. ^rst-80295ee901a981cc

# Intersect (Boolean)

Section anchor. ^rst-d7f3f5f87134067e

**UI reference**
:Mode:      Edit Mode
:Menu:      **Face → Intersect (Boolean)**
Performs Boolean operations between the selected and unselected geometry.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_face_intersect-boolean_example.png).
Selecting a sphere and performing an Intersection, Union, and Difference
with a cube.

**Tip**
Hide geometry by pressing **H** to exclude it from the operation,
then **Alt-H** afterwards to unhide it again.

**See also**
The [Boolean Modifier](../../../modifiers/generate/booleans.md) can perform these same operations
non-destructively between different mesh objects.

The [bpy.ops.screen.redo_last](../../../../interface/undo_redo.md#^rst-aef268894086f8e8) panel offers the following options:

**Boolean Operation**
**:Intersect:**
Only keep the volume that's inside both the selected and the unselected geometry.
**:Union:**
Remove the interior faces between the selected and the unselected geometry.
**:Difference:**
Cut the selected geometry out of the unselected geometry, then remove the selected geometry.

**Solver**
Algorithm used to perform the Boolean operation.

**:Float:**
Uses a simple solver which offers good performance but lacks support for overlapping geometry.

**Merge Threshold**
Tolerance for close faces to be considered touching.
It may be useful to increase this when some intersections aren't detected that should be and
when extra geometry is being created because edges aren't detected as overlapping.

**Warning**
A threshold approaching the size of faces may cause very slow calculation.
In general, keep this value small.

**:Exact:**
Uses a complex solver which offers the best results and has full
support for overlapping geometry, but is much slower.

**Swap**
When using *Difference*, cut the unselected geometry out of the selected geometry instead
of the other way around.

**Self Intersection**
Correctly handle self-intersection in the participating geometry, at the cost of performance.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/face/intersect_boolean.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/editing/face/intersect_boolean.html)
