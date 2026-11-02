---
title: "Intersect (Knife)"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/editing/face/intersect_knife.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/face/intersect_knife.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/face/intersect_knife.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.ops.mesh.intersect`. ^rst-cf3ee2fc81f4a35c

# Intersect (Knife)

Section anchor. ^rst-a8d107e0cb49b146

**UI reference**
:Mode:      Edit Mode
:Menu:      **Face → Intersect (Knife)**
Creates new edges along the lines where faces intersect.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_face_intersect-knife_before.png).
Before intersect.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_face_intersect-knife_after.png).
After intersect.

**See also**
[Intersect (Boolean)](intersect_boolean.md) in *Union* mode doesn't
just create intersection edges, but also removes faces that end up enclosed in a volume.

## Options

Section anchor. ^rst-5f809b08bcb61de5

**Source**
**Self Intersect**
Intersect selected faces with other selected faces.
**Selected/Unselected**
Intersect selected faces with unselected faces.

**Separate Mode**
Whether to disconnect faces from each other after edge creation.

- :All: Disconnect all faces at each intersection edge.
- :Cut: If *Source* is set to *Selected/Unselected*, only disconnect the selected faces
from the unselected ones. Otherwise, this option does the same as *All*.
- :Merge: Connect all faces at each intersection edge.

**Table — structured rows**
Table option: :widths: 1 1 1
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_face_intersect-knife_separate-all.png).
Separate All: the cylinder and the plane stay separate and are each split in two.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_face_intersect-knife_separate-cut.png).
Separate Cut: the cylinder and the plane stay separate.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_face_intersect-knife_separate-merge.png).
Merge: the cylinder and the plane are connected to each other.

**Solver**
Algorithm used to calculate the intersections.

**Float**
Uses a simple solver which offers good performance but lacks support for overlapping geometry.

**Merge Threshold**
Tolerance for close faces to be considered touching.
It may be useful to increase this when some intersections aren't detected that should be and
when extra geometry is being created because edges aren't detected as overlapping.

**Warning**
A threshold approaching the size of faces may cause very slow calculation.
In general, keep this value small.

**Exact**
Uses a complex solver which offers the best results and has full
support for overlapping geometry, but is much slower.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/face/intersect_knife.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/editing/face/intersect_knife.html)
