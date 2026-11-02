---
title: "Editing Channels"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/graph_editor/channels/editing.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/graph_editor/channels/editing.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/graph_editor/channels/editing.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Editing Channels

Section anchor. ^rst-3affa4eabafc6dbc

Reference anchor: `bpy.ops.anim.channels_delete`. ^rst-192d6ef672aebbf6

## Delete Channels

Section anchor. ^rst-81e88ce3140c82c6

**UI reference**
:Menu:      **Channel → Delete Channels**
:Shortcut:  **Delete**, **X**
Removes the selected channels from the current [action](../../../animation/actions.md).

**Warning**
Make sure the mouse cursor is hovering over the channel region before using
the keyboard shortcuts. If it's hovering over the main region, you'll only
delete the selected keyframes, not the full channels.

Reference anchor: `bpy.ops.anim.channels_group`. ^rst-e9b89ea978d570bf

Reference anchor: `bpy.ops.anim.channels_ungroup`. ^rst-d827d408a62ff087

## Un/Group Channels

Section anchor. ^rst-e7c6ba5c4d348e1b

**UI reference**
:Menu:      **Channel → Un/Group Channels**
:Shortcut:  **Ctrl-Alt-G**, **Ctrl-G**
Un/Groups the selected channels into a collection that can be renamed by double-clicking its name.
Grouping channels helps keep the view more organized.

Reference anchor: `bpy.ops.anim.channels_setting_toggle`. ^rst-dc048b097918fb15

Reference anchor: `bpy.ops.anim.channels_setting_enable`. ^rst-658a15a63b57930e

Reference anchor: `bpy.ops.anim.channels_setting_disable`. ^rst-afa9df119e0d7254

## Toggle/Enable/Disable Channel Settings

Section anchor. ^rst-62f93480a34a1efb

**UI reference**
:Menu:      **Channel → Toggle/Enable/Disable Channel Settings**
:Shortcut:  **Shift-W**, **Shift-Ctrl-W**, **Alt-W**
Toggles, enables, or disables a certain setting for the selected channels:

**Protect**
When a channel is protected (closed padlock icon), it can't be edited.
Instead of pressing **Shift-W** and selecting *Toggle*,
you can also simply press **Tab**.
**Mute**
When a channel is muted (empty checkbox), it doesn't affect the animation.

Reference anchor: `bpy.ops.anim.channels_editable_toggle`. ^rst-39d21eeaa7899bab

## Toggle Channel Editability

Section anchor. ^rst-6c3e31eb0a062ebc

**UI reference**
:Menu:      **Channel → Toggle Channel Editability**
:Shortcut:  **Tab**
Locks or unlocks a channel for editing.

Reference anchor: `editors-graph-fcurves-settings-extrapolation`. ^rst-9db375b45f573841

Reference anchor: `bpy.ops.graph.extrapolation_type`. ^rst-51b174f98c286940

## Extrapolation Mode

Section anchor. ^rst-01a17aa3fbe275e3

**UI reference**
:Menu:      **Channel → Extrapolation Mode**
:Shortcut:  **Shift-E**
Changes how the curve behaves before its first keyframe and after its last keyframe.

**:Constant:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_graph-editor_fcurves_introduction_extrapolate1.png).
> Figure option: :align: right
> Figure option: :width: 300px
Constant extrapolation.

Continue in a straight line, keeping the same value as the first/last keyframe.
This is the default.

**:Linear:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_graph-editor_fcurves_introduction_extrapolate2.png).
> Figure option: :align: right
> Figure option: :width: 300px
Linear extrapolation.

Continue in a straight line, keeping the same slope as on the first/last keyframe.

**:Make Cyclic:**
Repeat the whole curve. This works by adding a [Cycles modifier](../fcurves/modifiers.md#^rst-36e3ebcebe64764b).

**:Clear Cyclic:**
Remove the above modifier, making the curve non-repeating again.

Reference anchor: `bpy.ops.graph.fmodifier_add`. ^rst-3127b4ef0bf3f084

## Add F-Curve Modifier

Section anchor. ^rst-a8f5a6a42a3b0256

**UI reference**
:Menu:      **Channel → Add F-Curve Modifier**
:Shortcut:  **Shift-Ctrl-M**
Shows a submenu from where you can add a [modifier](../fcurves/modifiers.md)
to the active curve. Settings for these modifiers can be found in **Sidebar → Modifiers**.

Reference anchor: `bpy.ops.graph.fmodifier_remove`. ^rst-42fb24dd5cd5774f

## Delete F-Curve Modifiers

Section anchor. ^rst-6e4333eef06eb265

**UI reference**
:Menu:      **Channel → Delete F-Curve Modifiers**
Removes modifiers from the selected F-Curves.

**Mode**
Determines which modifiers are removed.

**:Remove All:**
Removes all modifiers from the selected F-Curves.
**:Remove First:**
Removes only the first modifier from each selected F-Curve, regardless of modifier type.
**:Remove Type:**
Removes only modifiers matching the selected modifier type from the selected F-Curves.

**Type**
The modifier type to remove when using **Remove Type**.

Reference anchor: `bpy.ops.graph.hide`. ^rst-5649daa45966257b

Reference anchor: `bpy.ops.graph.reveal`. ^rst-9720056696cb1b9e

## Show/Hide

Section anchor. ^rst-a78ef9bd4aa136bf

**Hide Selected Curves **H****
Hides the selected curves.
**Hide Unselected **Shift-H****
Hides all curves except the selected ones.
**Reveal Curves **Alt-H****
Shows all previous hidden curves.

Reference anchor: `bpy.ops.anim.channels_expand`. ^rst-08bd09f3ebab953d

Reference anchor: `bpy.ops.anim.channels_collapse`. ^rst-674f7b2661b006b1

## Expand/Collapse Channels

Section anchor. ^rst-50f2041502f15c4f

**UI reference**
:Menu:      **Channel → Expand/Collapse Channels**
:Shortcut:  **NumpadPlus**, **NumpadMinus**
Expands or collapses the selected headers.

Reference anchor: `bpy.ops.anim.channels_move`. ^rst-063b9d49fa81b5cb

## Move

Section anchor. ^rst-2361500be58dfc55

**UI reference**
:Menu:      **Channel → Move...**
Lets you reorder the selected channels or slots in the list:

- To the top **Shift-PageUp**
- Up one line **PageUp**
- Down one line **PageDown**
- To the bottom **Shift-PageDown**

Reference anchor: `bpy.ops.anim.channels_fcurves_enable`. ^rst-49735f95d0f89f50

## Revive Disabled F-Curves

Section anchor. ^rst-8fb6cfcdcf76efc6

**UI reference**
:Menu:      **Channel → Revive Disabled F-Curves**
Clears the "disabled" tag from all F-Curves to get broken F-Curves working again.
(A curve is broken if it references a property that doesn't exist.)

Reference anchor: `bpy.ops.graph.keys_to_samples`. ^rst-03ff3d50307fe29e

## Keys to Samples

Section anchor. ^rst-4536d497b91c8295

**UI reference**
:Menu:      **Channel → Keys to Samples**
:Shortcut:  **Alt-C**
Switches the selected curves from interpolating between a set of keyframes to using
a sampled value at each full frame.
**This is a destructive process that removes the ability to edit the curve.**
It's mainly used to reduce the file size with large datasets, as samples take up
less space than keyframes.

Between samples (on subframes), the curve interpolates linearly.

Reference anchor: `bpy.ops.graph.samples_to_keys`. ^rst-359ef7a19962dfd2

## Samples to Keys

Section anchor. ^rst-4883c4c7c2f9a88f

**UI reference**
:Menu:      **Channel → Samples to Keys**
Switches the selected curves from using samples to using keyframes, making them editable.
Note that this creates a keyframe on every frame.

Reference anchor: `bpy.ops.graph.sound_to_samples`. ^rst-6af67e2a54f67136

## Sound to Samples

Section anchor. ^rst-84fc4091661e2ccb

**UI reference**
:Menu:      **Channel → Sound to Samples**
Creates a sampled curve based on a sound file. Use *Samples to Keys* if you need to edit it.

**Lowest Frequency**
Cutoff frequency of a high-pass filter that is applied to the audio data.
**Highest Frequency**
Cutoff frequency of a low-pass filter that is applied to the audio data.
**Attack Time**
Value for the hull curve calculation that tells how fast the hull curve can rise.
The lower the value, the steeper it can rise.
**Release Time**
Value for the hull curve calculation that tells how fast the hull curve can fall.
The lower the value, the steeper it can fall.
**Threshold**
Minimum amplitude value needed to influence the hull curve.

**Accumulate**
Only the positive differences of the hull curve amplitudes are summarized to produce the output.
**Additive**
The amplitudes of the hull curve are summarized. If *Accumulate* is enabled,
both positive and negative differences are accumulated.
**Square**
Gives the output as a square curve.
Negative values always result in -1, and positive ones in 1.

**Square Threshold**
All values lower than this threshold result in 0.

Reference anchor: `bpy.ops.graph.channels_bake`. ^rst-ee6ca08943754f9d

## Bake Channels

Section anchor. ^rst-6b2f02ef13f8dd96

**UI reference**
:Menu:      **Channel → Bake Channels**
Generates new keyframes for the selected curves.

**Frame Range**
The range that will be baked. Defaults to the scene range or preview range.
**Frame Step**
Distance between keyframes. Can be used to create a keyframe every 10 frames or even every half frame.
**Remove Outside Range**
Removes existing keys outside the specified baking range.
**Interpolation Type**
The [interpolation type](../fcurves/properties.md#^rst-b9a668cb50516849) for the new keys.
**Bake Modifiers**
If enabled, the new keyframes are based on the modified curve, and the modifiers get deleted.

If disabled, the new keyframes are based on the original curve, and the modifiers stay applied.

Reference anchor: `bpy.ops.graph.euler_filter`. ^rst-974ff43aabbd0fa7

## Discontinuity (Euler) Filter

Section anchor. ^rst-bc4a8dec51fe8151

**UI reference**
:Menu:      **Channel → Discontinuity (Euler) Filter**
Cleans up Euler rotation channels that suffer from [Gimbal Lock](../../../glossary/index.md#^rst-adba3123d0268ca5).
The channels of all three euler rotation axes need to be selected for this to work.

Reference anchor: `bpy.ops.anim.channels_view_selected`. ^rst-0827c63d518861ea

## Frame Selected Channels

Section anchor. ^rst-e86509766b694f6f

**UI reference**
:Menu:      **Channel → Frame Selected Channels**
:Shortcut:  **NumpadPeriod**
Pans and zooms the view to show all keyframes of the selected curves.
You can also click a channel with **Alt-MMB**.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/graph_editor/channels/editing.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/graph_editor/channels/editing.html)
