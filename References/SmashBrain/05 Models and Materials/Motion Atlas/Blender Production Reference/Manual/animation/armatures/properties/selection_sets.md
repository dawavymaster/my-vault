---
title: "Selection Sets"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: animation/armatures/properties/selection_sets.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/properties/selection_sets.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/properties/selection_sets.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.SelectionSet`. ^rst-a7fbbb53dcb9535d

# Selection Sets

Section anchor. ^rst-33eab6b958dcb5db

**UI reference**
:Mode:      Pose Mode
:Panel:     **Armature → Selection Sets**
Selection Sets are a feature that allows the definition of sets of bones for easy selection while animating.
The sets can be created in local and linked armature overrides.

Reference anchor: `bpy.types.Object.active_selection_set`. ^rst-0a49dc05da604159

**Selection Set**
A [ui-list-view](../../../interface/controls/templates/list_view.md#^rst-30b0b2b861105e66) listing all selection sets for the selected armature.
Here, selection sets can be renamed by double clicking on the name.

Reference anchor: `bpy.types.SelectionSet.is_selected`. ^rst-55f9e91d2ece2fd3

To the right of the name is a check box to include that selection set when copying to the clipboard.

### Specials
Reference anchor: `bpy.ops.pose.selection_set_delete_all`. ^rst-d56be677b07d6eca

**Delete All Sets**
Removes all selection sets from the list.

Reference anchor: `bpy.ops.pose.selection_set_remove_bones`. ^rst-4b068c058bca0383

**Remove Selected Bones from All Sets**
Removes the selected bones from all selection sets.

Reference anchor: `bpy.ops.pose.selection_set_copy`. ^rst-ee38b548c04ec799

**Copy Selected Set(s)**
Copies the selected set to Blender's clipboard.

Reference anchor: `bpy.ops.pose.selection_set_paste`. ^rst-999b5b7ec467de74

**Paste Selected Set(s)**
Pastes a selection set from Blender's clipboard.

-----

Reference anchor: `bpy.ops.pose.selection_set_assign`. ^rst-f4b5e0f6c5068036

**Assign**
Assigns the selected bones to the active selection set.

Reference anchor: `bpy.ops.pose.selection_set_unassign`. ^rst-78d4038ef31cdee2

**Remove**
Removes the selected bones to the active selection set.

Reference anchor: `bpy.ops.pose.selection_set_select`. ^rst-a6202408c5ab3bf0

**Select**
Selects all the bones in the active selection set.

Reference anchor: `bpy.ops.pose.selection_set_deselect`. ^rst-bd269f3d56e8c43f

**Deselect**
Deselects all the bones in the active selection set.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/properties/selection_sets.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/animation/armatures/properties/selection_sets.html)
