---
title: "Clear"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: scene_layout/object/editing/clear.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/editing/clear.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/editing/clear.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.ops.object.*clear`. ^rst-2a570e118c2b78db

# Clear

Section anchor. ^rst-8c58ae4a4010b825

**UI reference**
:Mode:      Object Mode
:Menu:      **Object → Clear → Location / Scale / Rotation / Origin**
:Shortcut:  **Alt-G**, **Alt-S**, **Alt-R**
Clearing transforms resets the transform values.
The objects location and rotation values are set to 0, and the scale to 1.

**Clear Location **Alt-G****
Clear (reset) the location of the selection.
This will move the selection back to the coordinates (0, 0, 0).
**Clear Scale **Alt-S****
Clear (reset) the scale of the selection.
This will change the scale to (1, 1, 1).
**Clear Rotation **Alt-R****
Clear (reset) the rotation of the selection.
This will set the rotation of the selection to 0 degrees in each plane.

Reference anchor: `bpy.ops.object.origin_clear`. ^rst-4be0aa04554716b1

**Clear Origin**
Clears (resets) the offset of the child objects origin from
the [Parent](parent.md).
This will cause child objects to move to the origin of the parent.
The relationship between the parent and child is not affected,
you can confirm the relationship is still intact by using the *Outliner* to
verify that the child object is still parented.

## Options

Section anchor. ^rst-2eeea708d680af69

**Clear Delta**
Clear the [delta transform](../properties/transforms.md#^rst-6428498e7145b6be) in addition to clearing the primary transforms.
(Appears in the [bpy.ops.screen.redo_last](../../../interface/undo_redo.md#^rst-aef268894086f8e8) panel.)

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/editing/clear.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/scene_layout/object/editing/clear.html)
