---
title: "Editing Strips"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/nla/editing/strip.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/nla/editing/strip.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/nla/editing/strip.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Editing Strips

Section anchor. ^rst-5d573f9499e6ff87

## Transform

Section anchor. ^rst-7a81dcd47494668d

**UI reference**
:Editor:    Nonlinear Animation
:Menu:      **Strip → Transform**
**Move **G****
Move the selected strips in time or to a different track.
**Extend **E****
Lets you quickly move the selected strips that are on a certain side of the Playhead.
This is handy if you need to, say, move all the strips after a certain time point to
the right to make space for new ones.

To use this operator, first select some or all strips and place your mouse cursor to
the left or right of the Playhead. Then, press **E**, move the mouse to move (only)
the strips on that side of the Playhead, and press **LMB** to confirm
(or **RMB** to cancel).

If a strip straddles the Playhead, only its starting/ending point will be moved
(again depending on the position of the mouse cursor).
**Scale **S****
Scales the selected strips, using the Playhead as the pivot point.

Reference anchor: `bpy.ops.nla.swap`. ^rst-b25759903c5a6a7e

### Swap

Section anchor. ^rst-7b4c6f5d813117ad

**UI reference**
:Editor:    Nonlinear Animation
:Menu:      **Strip → Transform → Swap**
:Shortcut:  **Alt-F**
Swap the order of the selected strips in their track.

Reference anchor: `bpy.ops.nla.move_up`. ^rst-ab581e86b69c2c10

### Move Up

Section anchor. ^rst-3543286a4add1ac7

**UI reference**
:Editor:    Nonlinear Animation
:Menu:      **Strip → Transform → Move Up**
:Shortcut:  **PageUp**
Move selected strips up a track if there is room.

Reference anchor: `bpy.ops.nla.move_down`. ^rst-e3ea02ee39ba413a

### Move Down

Section anchor. ^rst-08018b59a69ab2bd

**UI reference**
:Editor:    Nonlinear Animation
:Menu:      **Strip → Transform → Move Down**
:Shortcut:  **PageDown**
Move selected strips down a track if there is room.

Reference anchor: `bpy.ops.nla.snap`. ^rst-593c7a74f796d8ba

## Snap

Section anchor. ^rst-5669f3732bec762b

**UI reference**
:Editor:    Nonlinear Animation
:Menu:      **Strip → Snap**
**Selection to Current Frame**
Move the start of the selected strips to the current frame.
**Selection to Nearest Frame**
Move the start of the selected strips to the nearest full frame.
**Selection to Nearest Second**
Move the start of the selected strips to the nearest second.
**Selection to Nearest Marker**
Move the start of the selected strips to the nearest marker.

Reference anchor: `bpy.ops.nla.split`. ^rst-a67445830b262fee

## Split

Section anchor. ^rst-afc653ab4e263fe2

**UI reference**
:Editor:    Nonlinear Animation
:Menu:      **Strip → Split**
:Shortcut:  **Y**
Split the selected strips in two at the current frame.

Reference anchor: `bpy.ops.nla.duplicate`. ^rst-141f117939ac4164

## Duplicate

Section anchor. ^rst-0054c52064d750ba

**UI reference**
:Editor:    Nonlinear Animation
:Menu:      **Strip → Duplicate**
:Shortcut:  **Alt-D**
Creates copies of the selected strips, duplicating any actions they reference.
Editing the keyframes in a copied strip therefore doesn't affect the original.

Reference anchor: `bpy.ops.nla.duplicate_linked_move`. ^rst-b611a4fc5813848b

## Linked Duplicate

Section anchor. ^rst-778ac8044a7bfe42

**UI reference**
:Editor:    Nonlinear Animation
:Menu:      **Strip → Linked Duplicate**
:Shortcut:  **Shift-D**
Creates copies of the selected strips, reusing any actions they reference.
Editing the keyframes in a copied strip therefore also affects the original
(and vice versa). Blender warns you about this by highlighting the other strip in red.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_nla_editing_linked-strip-edit.png).
Linked duplicated strip being edited.

Reference anchor: `bpy.ops.nla.delete`. ^rst-2684439fcf55a62d

## Delete

Section anchor. ^rst-08aa292b86ab947b

**UI reference**
:Editor:    Nonlinear Animation
:Menu:      **Strip → Delete**
:Shortcut:  **Delete**, **X**
Deletes the selected NLA-Strips.

Reference anchor: `bpy.ops.nla.meta_add`. ^rst-bd1045025cecc1b5

## Make Meta

Section anchor. ^rst-739445957a609a7d

**UI reference**
:Editor:    Nonlinear Animation
:Menu:      **Strip → Make Meta**
:Shortcut:  **Ctrl-G**
Groups the selected NLA-strips into a meta strip.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_nla_strips_meta1.png).
> Figure option: :width: 320px
Select two or more strips.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_nla_strips_meta2.png).
> Figure option: :width: 320px
Combine them into a meta strip.

Reference anchor: `bpy.ops.nla.meta_remove`. ^rst-a68d259fc984bd2e

## Remove Meta

Section anchor. ^rst-5c6b860830398e13

**UI reference**
:Editor:    Nonlinear Animation
:Menu:      **Strip → Remove Meta**
:Shortcut:  **Ctrl-Alt-G**
Ungroups the selected meta strips, replacing them by their contents.

Reference anchor: `bpy.ops.nla.mute_toggle`. ^rst-d64e7fec4e133872

## Toggle Muting

Section anchor. ^rst-173078e73a6cbd8d

**UI reference**
:Editor:    Nonlinear Animation
:Menu:      **Strip → Toggle Muting**
:Shortcut:  **H**
Mutes or unmutes the selected strips. Muted strips have a dotted border and
don't influence the animation.

Reference anchor: `bpy.ops.nla.bake`. ^rst-d4ab3c7afdac57cf

## Bake Action

Section anchor. ^rst-fdf748e80a660cfc

**UI reference**
:Editor:    Nonlinear Animation
:Menu:      **Strip → Bake Action**
**UI reference**
:Editor:    3D Viewport
:Mode:      Object and Pose Modes
:Menu:      **Header → Object → Animation → Bake Action...**
The final motion of objects and bones depends not only on the keyframed animation,
but also on [F-Curve modifiers](../../graph_editor/fcurves/modifiers.md),
[drivers](../../../animation/drivers/introduction.md),
and [constraints](../../../animation/constraints/introduction.md).
The *Bake Action* operator computes this final motion and creates a corresponding
keyframe on every scene frame.

This can be useful for adding deviation to a cyclic action like a [Walk Cycle](../../../glossary/index.md#^rst-7ee1ccd8e0d8aaf1),
or to create a keyframe animation from drivers or constraints.

**Start Frame**
Start frame for baking.
**End Frame**
End frame for baking.
**Frame Step**
Number of frames to skip forward while baking each frame.
**Only Selected Bones**
Only key selected bones (Pose baking only).
**Visual Keying**
Keyframe from the final transformations (with constraints applied).
**Clear Constraints**
Remove all constraints from keyed object/bones, and do 'visual' keying.
**Clear Parents**
Bake animation onto the object then clear parents (objects only).
**Overwrite Current Action**
Bake animation into the current action instead of creating a new one
(useful for baking only part of bones in an armature).
**Clean Curves**
After baking curves, [remove redundant keys](../../graph_editor/fcurves/editing.md#^rst-e5cf3cfa6684e73a).
**Bake Data**
Which data transformations to bake.

- :Pose: Bake bone transformations.
- :Object: Bake object transformations.
**Channels**
Which channels to bake.

- :Location: Bake location channels.
- :Rotation: Bake rotation channels.
- :Scale: Bake scale channels.
- :B-Bone: Bake [B-Bone](../../../animation/armatures/bones/properties/bendy_bones.md) channels.
- :Custom Properties: Bake custom properties.

Reference anchor: `bpy.ops.nla.apply_scale`. ^rst-8898ef7dafaf2a81

## Apply Scale

Section anchor. ^rst-a94328c5bf60e7c3

**UI reference**
:Editor:    Nonlinear Animation
:Menu:      **Strip → Apply Scale**
:Shortcut:  **Ctrl-A**
Applies the scale of the selected strips to their referenced actions.

Reference anchor: `bpy.ops.nla.clear_scale`. ^rst-74b4af0eb007035b

## Clear Scale

Section anchor. ^rst-c66e505cd6518144

**UI reference**
:Editor:    Nonlinear Animation
:Menu:      **Strip → Clear Scale**
:Shortcut:  **Alt-S**
Resets the scale of the selected strips.

Reference anchor: `bpy.ops.nla.action_sync_length`. ^rst-83b0c252945377eb

## Sync Action Length

Section anchor. ^rst-34a4476214c76bae

**UI reference**
:Editor:    Nonlinear Animation
:Menu:      **Strip → Sync Action Length**
Resets the strip's length to that of its underlying action,
ensuring that it (only) plays from the action's first keyframe to its last.

**See also**
The Sync Length Now button in the [Sidebar](../sidebar.md#^rst-96e9cf9e981b66f9),
which does the same thing.

Reference anchor: `bpy.ops.nla.make_single_user`. ^rst-7733661437b43c5e

## Make Single User

Section anchor. ^rst-d0a497ea34e32d74

**UI reference**
:Editor:    Nonlinear Animation
:Menu:      **Strip → Make Single User**
:Shortcut:  **U**
Duplicates actions where necessary so that each selected strip has its own action that's not used
by any others. This way, you can edit the keyframes in the selected strips knowing that you won't
affect any other part of the animation.

**Note**
This does not recursively go inside meta strips.

Reference anchor: `bpy.ops.nla.tweakmode_enter`. ^rst-e333f6e99cfa1aa3

## Start Editing Stashed Action

Section anchor. ^rst-dfdc851239a963aa

**UI reference**
:Editor:    Nonlinear Animation
:Menu:      **Strip → Start Editing Stashed Action**
:Shortcut:  **Shift-Tab**
Enters Tweak Mode for the selected strip's action, making its keyframes available for editing in
e.g. the [Graph Editor](../../graph_editor/introduction.md). In addition, marks the strip's
track as *Solo*, muting all the other tracks -- this way, they no longer influence the animation
and you can focus exclusively on the action you're editing.

While the menu item refers to stashed (muted) actions, this only reflects the typical use case.
It works on unmuted actions as well.

When you're done editing, click **Strip → Stop Editing Stashed Action**
or press **Shift-Tab** again.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_nla_editing_nla-mode.png).
> Figure option: :width: 320px
Strip in NLA mode.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_nla_editing_edit-mode.png).
> Figure option: :width: 320px
Strip in Tweak mode.

## Start Tweaking Strips Actions (Full Stack)

Section anchor. ^rst-baeac3fdfa360688

**UI reference**
:Editor:    Nonlinear Animation
:Menu:      **Strip → Start Tweaking Strips Actions (Full Stack)**
:Shortcut:  **Tab**
Enters Tweak Mode for the selected strip's action, making its keyframes available for editing.
Leaves all the other tracks enabled so that you can still see their effects while making changes.

When you're done, click **Strip → Stop Tweaking Strips Actions**
or press **Tab** again.

**Note**
For transitions above the tweaked strip, keyframe remapping will fail
for channel values that are affected by the transition.
A workaround is to tweak the active strip without evaluating the upper NLA stack.

## Start Tweaking Strips Actions (Lower Stack)

Section anchor. ^rst-930c2b7fec21b902

**UI reference**
:Editor:    Nonlinear Animation
:Menu:      **Strip → Start Tweaking Strips Actions (Lower Stack)**
Enters Tweak Mode for the selected strip's action, making its keyframes available for editing.
Mutes any tracks above the current one so that they don't influence the animation while making changes.

When you're done, click **Strip → Stop Tweaking Strips Actions** or press **Tab**.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/nla/editing/strip.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/nla/editing/strip.html)
