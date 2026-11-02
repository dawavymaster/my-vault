---
title: "Selecting Surface Elements"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/surfaces/selecting.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/surfaces/selecting.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/surfaces/selecting.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Selecting Surface Elements

Section anchor. ^rst-051d361288dc8c84

When editing a Surface object, it's only possible to select control points.
There are no edges, faces, or Bézier handles.

**See also**
[Selecting](../../interface/selecting.md) for general information about selecting items in Blender.
## Select All

Section anchor. ^rst-0f823281b7f0c062

**UI reference**
:Mode:      Edit Mode
:Menu:      **Select → All**
:Shortcut:  **A**
Select all control points.

## Select None

Section anchor. ^rst-0b3d5de4d6d1b9c3

**UI reference**
:Mode:      Edit Mode
:Menu:      **Select → None**
:Shortcut:  **Alt-A**
Deselect all control points.

## Select Invert

Section anchor. ^rst-0aaf5896a4ddd9f5

**UI reference**
:Mode:      Edit Mode
:Menu:      **Select → Invert**
:Shortcut:  **Ctrl-I**
Select all the unselected control points and deselect the selected ones.

## Box Select

Section anchor. ^rst-743a8c5192bdeede

**UI reference**
:Mode:      Edit Mode
:Menu:      **Select → Box Select**
:Shortcut:  **B**
See [bpy.ops.*.select_box](../../interface/selecting.md#^rst-a9dcca8b5079732f).

## Circle Select

Section anchor. ^rst-7b29d1ba20497fda

**UI reference**
:Mode:      Edit Mode
:Menu:      **Select → Circle Select**
:Shortcut:  **C**
See [bpy.ops.*.select_circle](../../interface/selecting.md#^rst-620302cd33112670).

## Lasso Select

Section anchor. ^rst-a1a78d290abba00c

**UI reference**
:Mode:      Edit Mode
:Menu:      **Select → Lasso Select**
:Shortcut:  **Ctrl-RMB**
See [bpy.ops.*.select_lasso](../../interface/selecting.md#^rst-d71409a5838f4312).

## Select Random

Section anchor. ^rst-d74a7f790c5f1ef8

**UI reference**
:Mode:      Edit Mode
:Menu:      **Select → Select Random**
Adds random control points to the selection. The [bpy.ops.screen.redo_last](../../interface/undo_redo.md#^rst-aef268894086f8e8)
panel offers the following options:

**Ratio**
The ratio of control points that should end up selected, e.g. 0.5 to select half of all points
(that are not [hidden](../../scene_layout/object/editing/show_hide.md)).

Note that the existing selection is ignored: if half of the control points are already selected,
setting *Ratio* to 0.1 won't deselect anything, nor will it select 10% of the unselected
points. Instead, it always picks 10% of *all* visible points and adds them to the selection.
**Random Seed**
A number that influences which specific control points get picked.
**Action**
- :Select: Add random control points to the selection.
- :Deselect: Remove random control points from the selection.

## Checker Deselect

Section anchor. ^rst-87018e67a1d048e1

**UI reference**
:Mode:      Edit Mode
:Menu:      **Select → Checker Deselect**
Deselects control points according to a repeating pattern, starting at the active point.
For example, if *Deselected* is set to 2 and *Selected* to 3, the operator will
deselect the first two consecutive points, leave the next three unchanged, deselect
the two that come after those, and so on. This is done in both the "horizontal" and
"vertical" direction of the grid.

**Deselected**
The number of control points to deselect in each pattern repetition.
**Selected**
The number of control points to leave unchanged in each pattern repetition.
**Offset**
Offset from the starting point.

## Select More/Less

Section anchor. ^rst-6cd9da13ee7433a1

**UI reference**
:Mode:      Edit Mode
:Menu:      **Select → More/Less**
:Shortcut:  **Ctrl-NumpadPlus** / **Ctrl-NumpadMinus**
Expands or contracts the selection based on the currently selected control points.

**More**
Adds the neighbors of the selected control points to the selection.
**Less**
Removes the control points with at least one unselected neighbor from the selection.

## Select Linked

Section anchor. ^rst-e59ceb59cd2aae25

**UI reference**
:Mode:      Edit Mode
:Menu:      **Select → Select Linked**
:Shortcut:  **Ctrl-L**, **L**
Press **Ctrl-L** to select all control points that are "linked to" (belong to the same
surface as) a control point that's already selected.

Alternatively, press **L** to select the control point under the mouse cursor and all
control points that are linked to it.

## Select Similar

Section anchor. ^rst-776ab2aef65934eb

**UI reference**
:Mode:      Edit Mode
:Menu:      **Select → Select Similar**
:Shortcut:  **Shift-G**
Selects control points that are similar in some way to a selected control point.
The [bpy.ops.screen.redo_last](../../interface/undo_redo.md#^rst-aef268894086f8e8) panel provides options for this:

**Type**
Which property to compare for determining similarity.

**:Type:**
This option does not apply for Surfaces because, unlike Curves, they only support one handle type.
**:Radius:**
Selects control points that have a similar Radius value.
See [Transform Panel](properties/transform_panel.md).
**:Weight:**
Selects control points that have a similar Weight value.
See [Transform Panel](properties/transform_panel.md).
- :Direction: Selects control points that have a similar normal vector.

**Compare**
How to compare unselected control points to selected ones.

**:Equal:**
Select control points whose property is equal to that of a selected point.
**:Greater:**
Select control points whose property is greater than or equal to the smallest property
among the selected points.
**:Less:**
Select control points whose property is less than or equal to the greatest property
among the selected points.
**Threshold**
Tolerance value for also including control points whose property is close to the property
of a selected point. For example, if a selected control point has a Weight of 0.6 and
the *Threshold* is set to 0.1, *Select Similar* will include all control points that have
a Weight between 0.5 and 0.7.

Reference anchor: `bpy.ops.curve.select_row`. ^rst-be35847c513a1266

## Select Control Point Row

Section anchor. ^rst-6a4f0a3d2ce04a7f

**UI reference**
:Mode:      Edit Mode
:Menu:      **Select → Control Point Row**
:Shortcut:  **Shift-Ctrl-R**
Selects the control points that are on the same grid line as the active one (similar to
[edge loop selection](../meshes/selecting/loops.md#^rst-2b3967af2981567f) for meshes).
Invoke the operator again to use the grid line in the other direction.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/surfaces/selecting.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/surfaces/selecting.html)
