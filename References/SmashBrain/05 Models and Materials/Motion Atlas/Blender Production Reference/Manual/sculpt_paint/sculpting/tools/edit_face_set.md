---
title: "Edit Face Set"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: sculpt_paint/sculpting/tools/edit_face_set.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/tools/edit_face_set.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/tools/edit_face_set.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Edit Face Set

Section anchor. ^rst-a6e61c536587417b

**UI reference**
:Mode:      Sculpt Mode
:Tool:      **Toolbar → Edit Face Set**
:Operator:  [bpy.ops.sculpt.face_set_edit](../editing/face_sets.md#^rst-71e40b7d36871a4e)
Edits the [Face Set](../editing/face_sets.md) under the cursor.

## Tool Settings

Section anchor. ^rst-c629453816c1ead8

**Mode**
The operation to apply to the face set.

**:Grow Face Set:**
Grows the face sets boundary by one face based on mesh topology.
This is also available as a [shortcut operator](../editing/face_sets.md#^rst-71e40b7d36871a4e)
via **Ctrl-W**.
**:Shrink Face Set:**
Shrinks the face sets boundary by one face based on mesh topology.
This is also available as a [shortcut operator](../editing/face_sets.md#^rst-71e40b7d36871a4e)
via **Ctrl-Alt-W**.
**:Delete Geometry:**
Deletes the faces that are assigned to the face set.
**:Fair Positions:**
Creates a perfectly flat and smooth geometry patch from the face set.
This is the ideal way to trim parts of your mesh
if the vertex count is too high for other operations,
or the vertex IDs must not be altered
(Like when using [Multires](../../../modeling/modifiers/generate/multiresolution.md) sculpting).
**:Fair Tangency:**
Creates a smooth as possible geometry patch from the face set
by minimizing changes in vertex [tangents](../../../glossary/index.md#^rst-4a0aaf1ad530670d).
This is ideal for creating smooth curved surfaces on complex topology,
where just using the smooth brush will not lead to desired results

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_sculpt_fairing_none.png).
Before fairing.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_sculpt_fairing_positions.png).
After using Fair Positions.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_sculpt_fairing_tangency.png).
After using Fair Tangency.

**Strength**
The amount of effect the filter has on the mesh.
This setting is only available for the fairing operations.

**Modify Hidden**
Apply the edit operation to hidden face sets.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/tools/edit_face_set.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/sculpt_paint/sculpting/tools/edit_face_set.html)
