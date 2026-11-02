---
title: "Poke Faces"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/editing/face/poke_faces.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/face/poke_faces.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/face/poke_faces.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.ops.mesh.poke`. ^rst-f30f247fafa617b3

# Poke Faces

Section anchor. ^rst-d3a2ea52787a7ace

**UI reference**
:Mode:      Edit Mode
:Menu:      **Face → Poke Faces**
Splits each selected face into a triangle fan with a newly created vertex in the middle.
This new vertex can further be raised or lowered to create a pyramid/cone.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_face_poke-faces_before.png).
Before poking.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_face_poke-faces_after.png).
After poking.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_face_poke-faces_offset.png).
Adding a Poke Offset.

## Options

Section anchor. ^rst-5f809b08bcb61de5

**Poke Offset**
Distance to move the new center vertex along the face normal.
**Offset Relative**
Make the *Poke Offset* relative to face size. More specifically, this multiplies the offset
for each face by the average distance from its center to its corners.
**Poke Center**
How to determine the position of the face center:

**Weighted Median**
Use the average position of the face corners, weighted by the lengths of those
corners' neighboring edges.
**Median**
Use the average position of the face corners.
**Bounds**
Use the center of the bounding box.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/face/poke_faces.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/editing/face/poke_faces.html)
