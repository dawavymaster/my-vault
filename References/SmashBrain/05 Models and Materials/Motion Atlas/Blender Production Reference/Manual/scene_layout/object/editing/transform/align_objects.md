---
title: "Align Objects"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: scene_layout/object/editing/transform/align_objects.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/editing/transform/align_objects.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/editing/transform/align_objects.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.ops.object.align`. ^rst-3f35317d3082c051

# Align Objects

Section anchor. ^rst-8413df17a18b6fcf

**UI reference**
:Mode:      Object Mode
:Menu:      **Object → Transform → Align Objects**
The Align tool is used to align multiple selected objects so they line up on a specified axis.

### Options
**High Quality**
Uses more precise math to better determine the locations for the objects.
In case of positive or negative bounding box alignment,
if one or more of the selected objects have any rotation transformations
(or delta rotation transformations), it is recommended to check *High Quality*
so that their bounding box is calculated with precision for all three global axes.
**Align Mode**
The *Align Mode* control will define what part of the objects will be aligned:

**:Centers:**
The objects centers.
**:Positive Sides/Negative Sides:**
The positive or negative sides (on the global axes) of their respective bounding boxes.
**Relative To**
The *Relative To* control will let us choose to align the objects to:

- :Active: The active object.
- :Selection: The median point of the selection.
:3D Cursor: The current position of the 3D Cursor.
- :Scene Origin: The global origin.
**Align X, Y, Z**
Chooses which axis to align the selected objects on.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/editing/transform/align_objects.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/scene_layout/object/editing/transform/align_objects.html)
