---
title: "Action Editor"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/dope_sheet/modes/action.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/dope_sheet/modes/action.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/dope_sheet/modes/action.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Action Editor

Section anchor. ^rst-42013bb969978733

While the *Dope Sheet* mode lets you work with keyframes of all animation in the
scene at the same time, the *Action Editor* mode focuses on the keyframes inside
a single [action](../../../animation/actions.md).

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_dope-sheet_action-editor.png).
The Action Editor.

Actions are Blender's container for animation data. Objects and other animatable
data-blocks reference actions to get animated by the animation data inside.
Data-blocks can reference one action as their *active action* and additional
actions through [Nonlinear Animation tracks](../../nla/tracks.md).

## Header

Section anchor. ^rst-3f86bbb9160b8090

Reference anchor: `dopesheet-action-action`. ^rst-4fdde38f3b524bda

**Action**
A [data-block menu](../../../interface/controls/templates/data_block.md#^rst-00f0f25bd9d2ab5a) that lets you change -- or clear -- the object's active action.

Reference anchor: `bpy.types.ActionSlot.name_display`. ^rst-72193a40ca3e5153

Reference anchor: `bpy.ops.anim.slot_new_for_id`. ^rst-3b5de01e5eefaa16

Reference anchor: `bpy.ops.anim.slot_unassign_from_id`. ^rst-6fa7c73e90b054d4

**Slot Display Name**
Name of the slot, for display in the user interface.
This name combined with the slot's data-block type is unique within its Action.

## Action Menu

Section anchor. ^rst-96e775166f351581

**Note**
The "Merge Animation" and "Separate Slots" operators will only work with
[directly-assigned actions](../../../animation/actions.md#^rst-7ec60a20d395ba82),
and will ignore actions referenced by NLA strips.

Reference anchor: `bpy.ops.anim.merge_animation`. ^rst-f90ea59bf42f7fb4

**Merge Animation**
This operator merges the animation of all selected objects into the animation of the
active object. Since the data is moved and not copied, the source Actions might end up
empty and without users.
Note that this will not only merge the object level Action, but Actions on related data-blocks
as well (See [Related data-blocks](../../../animation/actions.md#^rst-7ec60a20d395ba82)). As a result of that
this operator can also be used to merge Actions of one Object. For example
Translation & Rotation and animation on Shape Keys.

Reference anchor: `bpy.ops.anim.separate_slots`. ^rst-13d7712b67ad925e

**Separate Slots**
This splits all Slots of the Action on the active Object into separate Actions.
All users of those Slots will be re-assigned to their respective Action and
the newly created Actions are named after the Slot.
The source Action will not be deleted, but might end up with 0 users if no
[Fake User](../../../files/data_blocks.md#^rst-352fc6324e1ad566) is set.

Reference anchor: `bpy.ops.anim.replace_action`. ^rst-8d287ad4599b0de0

**Replace Action**
Shows a pop-up, in which you can choose another action.
The operator then looks at the action on the active object,
and finds all data-blocks that use that action. On all of those it replaces the action
with the one chosen in the pop-up.
Note that this does *not* replace the action on NLA strips and action constraints.
If those should be replaced see [Remap Users](../../outliner/editing.md#^rst-a253af9d4dd0cb6d).

Reference anchor: `bpy.ops.anim.replace_action_new`. ^rst-69fbcd4506e0d82e

**Replace with New Action**
Creates a new Action and replaces all users of the current Action with it.
The new Action is a duplicate of the original.

This operator ignores NLA Strips and Action Constraints.

Reference anchor: `bpy.ops.anim.slot_channels_move_to_new_action`. ^rst-ca619c0a85676820

**Move Slots to new Action**
This moves Slots selected in the [Channels Region](../../graph_editor/channels/introduction.md#^rst-a7dc18cc408e15c4)
to a newly created Action. All users of those Slots are re-assigned to the new Action.
If more than one Slot is selected, all Slots are moved into a single Action.

**Push Down Action**
Creates a new NLA track below the Action Track and moves the active action into it.
This is the same as clicking [Push Down Action](../../nla/tracks.md#^rst-1b06ee6477dd4b6a)
in the NLA editor.

**Stash Action**
Creates a new *muted* NLA track at the bottom of the NLA tracks and moves the active action into it.
In effect, this sets the action aside for later use, disabling it so it no longer
affects the animation. Later, you can choose to either unmute it again or delete it.

If you click *New Action* in the data-block menu for an object that already has an
active action, that previous action will be stashed automatically.

**Note**
Both *Push Down* and *Stash* leave the object without an active action (meaning the Action Editor
becomes empty and the action can no longer be edited). If you still want to make changes to the
action, you can select it in the NLA editor and press **Tab** to enter Tweak Mode.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/dope_sheet/modes/action.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/dope_sheet/modes/action.html)
