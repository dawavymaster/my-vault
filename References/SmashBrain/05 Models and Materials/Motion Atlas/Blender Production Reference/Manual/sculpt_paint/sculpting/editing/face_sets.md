---
title: "Face Sets"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: sculpt_paint/sculpting/editing/face_sets.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/editing/face_sets.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/editing/face_sets.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `sculpting-editing-facesets`. ^rst-576df2af6857dab4

# Face Sets

Section anchor. ^rst-d55f9106aaa673e3

This page details the face set related hotkey operators and menu operators in sculpt mode.

**Tip**
There is a face set pie menu that can be accessed with **Alt-W**.

Reference anchor: `bpy.ops.sculpt.face_sets_create`. ^rst-b3b5726477629286

## Face Set from Masked

Section anchor. ^rst-4c6415ee9a409af9

**UI reference**
:Mode:      Sculpt Mode
:Menu:      **Face Sets → Face Set from Masked**
Creates a new face set from [Masked Geometry](mask.md#^rst-5bb4aa651638113b).

## Face Set from Visible

Section anchor. ^rst-c6d42292c047db91

**UI reference**
:Mode:      Sculpt Mode
:Menu:      **Face Sets → Face Set from Visible**
Creates a new face set from all visible geometry.

## Face Set from Edit Mode Selection

Section anchor. ^rst-9e0e2ca5423b1528

**UI reference**
:Mode:      Sculpt Mode
:Menu:      **Face Sets → Face Set from Edit Mode Selection**
Creates a new face set corresponding to the Edit Mode face selection.

Reference anchor: `bpy.ops.sculpt.face_sets_init`. ^rst-d7f651e672ae52e2

## Initialize Face Sets

Section anchor. ^rst-7307d02bb51ce017

**UI reference**
:Mode:      Sculpt Mode
:Menu:      **Face Sets → Initialize Face Sets**
Initializes all face sets on the mesh at once based off one of several mesh attribute properties.

**Mode**
The mesh data attribute used to define the boundaries for the face sets.

- :By Loose Parts: Creates a new face set per discontinuous part of the mesh.
**:By Face Set Boundaries:**
Creates a face set for each isolated face set.
This mode is useful for splitting the patterns created by [Face Set Expand](expand.md#^rst-9eab899ad7e6f437)
into individual Face Sets for further editing.
- :By Materials: Creates a face set per [Material Slot](../../../render/materials/assignment.md#^rst-4e7d3faf2c55032c).
- :By Normals: Creates face sets for Faces that have similar [Normals](../../../modeling/meshes/structure.md#^rst-fb1b94549a36d557).
- :By UV Seams: Creates face sets using [UV Seams](../../../modeling/meshes/uv/unwrapping/seams.md) as boundaries.
- :By Edge Creases: Creates face sets using [Edge Creases](../../../modeling/meshes/editing/edge/edge_data.md#^rst-49314f9504b29740) as boundaries.
**:By Edge Bevel Weight:**
Creates face sets using [Bevel Weights](../../../modeling/meshes/editing/edge/edge_data.md#^rst-5a879dd9d4dd3e2f) as boundaries.
- :By Sharp Edges: Creates face sets using [Sharp Edges](../../../modeling/meshes/editing/edge/edge_data.md#^rst-c489de310315e868) as boundaries.

**Threshold**
The minimum value to consider a certain attribute a boundary when creating the face sets.

Reference anchor: `bpy.ops.sculpt.face_set_edit`. ^rst-71e40b7d36871a4e

## Grow/Shrink Face Sets

Section anchor. ^rst-ef7a854c1ba2c228

**UI reference**
:Mode:      Sculpt Mode
:Menu:      **Face Sets → Grow/Shrink Face Sets**
:Tool:      [Edit Face Set](../tools/edit_face_set.md)
:Shortcut:  **Ctrl-W**, **Ctrl-Alt-W**
Expands or contracts the face set under the cursor by adding or removing surrounding faces.

Reference anchor: `bpy.ops.mesh.face_set_extract`. ^rst-9518d3735dd02a7e

## Expand Face Set

Section anchor. ^rst-b65a63347a9f96e3

**Note**
More info on Face Set Expand at the [Expand page](expand.md#^rst-f15e772ad955a391).

## Extract Face Set

Section anchor. ^rst-4ed51a7e4e2f8b63

**UI reference**
:Mode:      Sculpt Mode
:Menu:      **Face Sets → Extract Face Set**
Creates a new mesh based on the selected face set.
Once the operator is initiated, hover over the face set and **LMB** to create the new mesh.
After the operator is finished the new mesh will be selected in Object Mode.

Reference anchor: `bpy.ops.sculpt.face_sets_randomize_colors`. ^rst-2336842f57d0d91c

## Randomize Colors

Section anchor. ^rst-930511ecb07efec5

**UI reference**
:Mode:      Sculpt Mode
:Menu:      **Face Sets → Randomize Colors**
Generates a new set of random colors to render the face sets in the 3D Viewport.

## Display Settings

Section anchor. ^rst-fcc4dddbcc30efe9

**UI reference**
:Mode:      Sculpt Mode
:Popover:   **Viewport Overlays -- Sculpt → Face Sets**
The face sets display can be toggled as a [viewport overlay](../../../editors/3dview/display/overlays.md).
In the overlay popover, the opacity of the face sets overlay can be adjusted
to make it more or less visible on the mesh.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/editing/face_sets.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/sculpt_paint/sculpting/editing/face_sets.html)
