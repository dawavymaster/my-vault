---
title: "Editing F-Curves"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/graph_editor/fcurves/editing.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/graph_editor/fcurves/editing.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/graph_editor/fcurves/editing.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Editing F-Curves

Section anchor. ^rst-3e1371e3f5063d22

## Transform

Section anchor. ^rst-824d82ad0993c439

**UI reference**
:Mode:      Edit Mode
:Menu:      **Key → Transform**
An F-Curve can be edited by transforming the locations of its keyframes.

**Move, Rotate, Scale**
Like other elements in Blender, keyframes can be
moved, rotated, and scaled as described in
[Basic Transformations](../../../scene_layout/object/editing/transform/introduction.md).
**Extend **E****
Lets you quickly move the selected keyframes that are on a certain side of the Playhead.
This is handy if you need to, say, move all the keyframes after a certain time point to
the right to make space for new ones.

To use this operator, first select some or all keyframes and place your mouse cursor to
the left or right of the Playhead. Then, press **E**, move the mouse to move (only)
the keyframes on that side of the Playhead, and press **LMB** to confirm
(or **RMB** to cancel).

**Tip**
You can also change the *Key Frame* and *Value* properties in
**Sidebar → F-Curve → Active Keyframe** if you want to specify exact numbers.

While transforming keyframes, you can hold **Shift** to move them more slowly for
better precision, or **Ctrl** to move them in coarse increments.

Reference anchor: `bpy.ops.graph.snap`. ^rst-6023ca842e68117d

## Snap

Section anchor. ^rst-39e41697826b1e36

**UI reference**
:Menu:      **Key → Snap**
:Shortcut:  **Shift-S**
Apart from using the snapping operators in this menu, you can also turn on
[snapping](../introduction.md#^rst-7127c1acc2291274) in the header.

**Selection to Current Frame**
Set the selected keyframes' time to the current frame.
**Selection to Cursor Value**
Set the selected keyframes' value to that of the [2D Cursor](../introduction.md#^rst-653782cf76cf2e7c).
**Selection to Nearest Frame**
Round the time of each keyframe to the nearest frame.
**Selection to Nearest Second**
Round the time of each keyframe to the nearest second.
You can use [Use Timecode](../introduction.md#^rst-dfa4e6ea8dfb4de4)
to show seconds instead of frames at the top of the editor.
**Selection to Nearest Marker**
Set the time of each keyframe to that of the nearest [marker](../../../animation/markers.md).
**Flatten Handles**
Flatten the *Bézier* handles for the selected keyframes.

**Table: Flatten Handles snapping example. — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_graph-editor_fcurves_editing_flatten-handles-1.png).
Before Flatten Handles.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_graph-editor_fcurves_editing_flatten-handles-2.png).
After Flatten Handles.

Reference anchor: `bpy.ops.graph.equalize_handles`. ^rst-a709bf0c389ee9c0

**Equalize Handles**
Ensure selected keyframes' handles have equal length.

**Side**
Which handles to affect (left, right, or both).
**Handle Length**
Length to make selected keyframes' Bézier handles.
**Flatten**
Make the values of the handles the same as their respective keyframes.

**Cursor to Selected **Ctrl-G****
Changes the time and value of the 2D Cursor to the average time and value of the selected keyframes.

Reference anchor: `bpy.ops.graph.snap_cursor_value`. ^rst-d67ce371b84623e8

**Cursor Value to Selection**
Changes the value of the 2D Cursor to the average value of the selected keyframes.

Reference anchor: `bpy.ops.graph.mirror`. ^rst-b6edc9c621b97bb9

## Mirror

Section anchor. ^rst-e9359baea9f648e1

**UI reference**
:Menu:      **Key → Mirror**
:Shortcut:  **Ctrl-M**
Mirrors the selected keyframes across a reference point.

**By Times over Current Frame**
Mirror horizontally across the current frame.
**By Times over First Selected Marker**
Mirror horizontally across the first selected marker.
**By Times over Zero Time**
Mirror horizontally across frame 0.
**By Values over Cursor Value**
Mirror vertically across the 2D Cursor's value.
**By Values over Zero Value**
Mirror vertically across value 0.

Reference anchor: `bpy.ops.graph.frame_jump`. ^rst-d86e41189eee5836

## Jump to Selected

Section anchor. ^rst-171614e421fcbec4

**UI reference**
:Menu:      **Key → Jump to Selected**
:Shortcut:  **Ctrl-G**
Places the 2D Cursor at the average time and value of the selected keyframes.

Reference anchor: `bpy.ops.graph.keyframe_insert`. ^rst-b215e7e3d250a42c

## Insert

Section anchor. ^rst-15ff3f10b5972436

**UI reference**
:Menu:      **Key → Insert**
:Shortcut:  **I**
Adds new keyframes and selects them. Previously selected keyframes stay selected too.

**All Channels**
Insert a keyframe on all visible and editable F-Curves using each curve's current value.
**Only Selected Channels**
Insert a keyframe on the selected F-Curves using each curve's current value.
**Only Active F-Curve**
Insert a keyframe on the active F-Curve using the curve's current value.
**Active Channels at Cursor**
Insert a keyframe on the active F-Curve at the 2D Cursor's value.
**Selected Channels at Cursor**
Insert a keyframe on the selected F-Curves at the 2D Cursor's value.

Reference anchor: `bpy.ops.graph.copy`. ^rst-20dce0cd8050d05a

Reference anchor: `bpy.ops.graph.paste`. ^rst-422211aacb88fb68

## Copy/Paste

Section anchor. ^rst-9f2349a7ed1a6921

**UI reference**
:Menu:      **Key → Copy**, **Key → Paste**
:Shortcut:  **Ctrl-C**, **Ctrl-V**
Use **Ctrl-C** to copy the selected keyframes and **Ctrl-V** to paste them.
After pasting, the [bpy.ops.screen.redo_last](../../../interface/undo_redo.md#^rst-aef268894086f8e8) panel provides some extra options:

**Frame Offset**
Offsets the pasted keyframes horizontally so that...

**Frame Start**
> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/graph_editor/fcurves/editing.rst#L175).

**Frame End**
> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/graph_editor/fcurves/editing.rst#L177).

**Frame Relative**
> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/graph_editor/fcurves/editing.rst#L179).

**No Offset**
> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/graph_editor/fcurves/editing.rst#L181).

**Value Offset**
Offsets the pasted keyframes vertically so that...

**Left Key**
> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/graph_editor/fcurves/editing.rst#L187).

**Right Key**
> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/graph_editor/fcurves/editing.rst#L189).

**Current Frame Value**
> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/graph_editor/fcurves/editing.rst#L191).

**Cursor Value**
> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/graph_editor/fcurves/editing.rst#L193).

**No Offset**
> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/graph_editor/fcurves/editing.rst#L195).

**Type**
**Mix**
Integrates the pasted keyframes with existing ones, only overwriting those that share a frame.
**Overwrite All**
Removes all previous keyframes in the target F-Curves.
**Overwrite Range**
Within each F-Curve, remove the existing keyframes that are in the range of the keyframes
pasted into it.
**Overwrite Entire Range**
Within each F-Curve, remove the existing keyframes that are in the range of all pasted
keyframes combined.

**Flipped**
If you copied keyframes from one or more pairs of
[symmetrically opposite bones](../../../animation/armatures/bones/editing/naming.md),
enabling this option will paste the keyframes of the left bones into the curves of the right ones
and vice versa. In addition, the values are inverted, effectively mirroring the animation.

Reference anchor: `bpy.ops.graph.duplicate_move`. ^rst-bb1b316b19e643e7

## Duplicate

Section anchor. ^rst-f351f23ea5ebc507

**UI reference**
:Menu:      **Key → Duplicate**
:Shortcut:  **Shift-D**
Duplicates the selected keyframes. You can reposition them by moving the mouse.

Reference anchor: `bpy.ops.graph.delete`. ^rst-99cdfc1fcc405a89

## Delete

Section anchor. ^rst-e5d2dce910a3d613

**UI reference**
:Menu:      **Key → Delete**
:Shortcut:  **X**, **Delete**
Pressing **X** or **Delete** opens a pop-up menu from where you can delete the selected keyframes.

Reference anchor: `bpy.ops.graph.handle_type`. ^rst-5bc6ea90e934b1ed

## Handle Type

Section anchor. ^rst-0488283b8f059976

**UI reference**
:Menu:      **Key → Handle Type**
:Shortcut:  **V**
Sets the [handle type](properties.md#^rst-8339f611ce5b3fd2) of the selected keyframes.

Reference anchor: `bpy.ops.graph.interpolation_type`. ^rst-090501c51fb3404b

## Interpolation Mode

Section anchor. ^rst-7f09756e30aca318

**UI reference**
:Menu:      **Key → Interpolation Mode**
:Shortcut:  **T**
Sets the [interpolation mode](properties.md#^rst-b9a668cb50516849) of the selected keyframes.
This determines the curve interpolation between each keyframe and the next.

Reference anchor: `bpy.ops.graph.easing_type`. ^rst-d3c66591305b7cce

## Easing Type

Section anchor. ^rst-e01c17dcddd7e7cc

**UI reference**
:Menu:      **Key → Easing Type**
:Shortcut:  **Ctrl-E**
Sets the [easing mode](properties.md#^rst-6b732e008590281b) of the selected keyframes.
This determines whether easing is applied to the left side, right side, or both sides of the
curve segments between each keyframe and the next.

## Density

Section anchor. ^rst-a72d0ceb42423cba

Reference anchor: `bpy.ops.graph.decimate`. ^rst-08a26d67ddd305fd

### Decimate

Section anchor. ^rst-2f61d9b6d4a2c9b0

**UI reference**
:Menu:      **Key → Density → Decimate (Ratio)**
:Menu:      **Key → Density → Decimate (Allowed Change)**
Simplifies an F-Curve by removing the keyframes that influence its shape the least.

**Mode**
How to pick the number of keyframes to delete.

**Ratio**
Deletes a certain percentage of keyframes.

**Remove**
The percentage of keyframes to remove.

**Error Margin**
Deletes as many keyframes as possible while ensuring the F-Curve's shape changes
no more than a certain amount.

**Max Error Margin**
How much the decimated curve may deviate from the original.

Reference anchor: `bpy.ops.graph.bake_keys`. ^rst-98fb939560dee1dc

### Bake Keyframes

Section anchor. ^rst-bb64a287dd360daf

**UI reference**
:Menu:      **Key → Density → Bake Keyframes**
:Shortcut:  **Shift-Alt-O**
Creates a keyframe at every frame.

**See also**
[Bake Channels](../channels/editing.md#^rst-ee6ca08943754f9d), which offers options on
what range to bake and how.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_graph-editor_fcurves_editing_sample.png).
F-Curve before baking.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_graph-editor_fcurves_editing_sample2.png).
F-Curve after baking.

Reference anchor: `bpy.ops.graph.clean`. ^rst-e5cf3cfa6684e73a

### Clean Keyframes

Section anchor. ^rst-1a7ba543b8b33533

**UI reference**
:Menu:      **Key → Density → Clean Keyframes**
:Shortcut:  **X**
Finds redundant keyframes among the selected ones and deletes them. A keyframe is seen as
redundant if it has the same value as its neighbors -- even if the curve segments around it
aren't flat.

**Tip**
This operator is likely to change the shape of the affected curves, so it's best run after
e.g. bulk keyframe insertion on all the bones of an armature (which creates useless keyframes
on bones that haven't moved) and before tweaking the curves by hand.

**Threshold**
Value threshold. By increasing this, you can also delete keyframes that *almost* have the
same value as their neighbors.

**Channels**
Cleans all the keyframes (even unselected ones) in the selected F-Curves.
If a curve is left with only one keyframe, it's deleted entirely.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_graph-editor_fcurves_editing_clean1.png).
F-Curve before cleaning.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_graph-editor_fcurves_editing_clean2.png).
F-Curve after cleaning.

## Blend

Section anchor. ^rst-54effc9354e5288d

**UI reference**
:Menu:      **Key → Blend**
:Shortcut:  **Alt-D**
Adjusts the values of the selected keyframes by a certain percentage. Select a blending operator,
move the mouse left or right to adjust the factor, and click **LMB** to confirm
(or **RMB** to cancel).

Several blending operators work based on "neighboring keyframes." This means that they divide the
selected keyframes into contiguous groups, then reference the unselected keyframes immediately
before and after each group.

Reference anchor: `bpy.ops.graph.breakdown`. ^rst-68e28be76531338a

### Breakdown

Section anchor. ^rst-fe604ccde3d44c1e

**UI reference**
:Menu:      **Key → Blend → Breakdown**
Sets the value of the selected keyframes to an interpolation of their neighbors.

**Factor**
At -1, the keyframes are set to the value of the left neighbor.

At 1, they're set to the value of the right neighbor.

For other factors, they're set to an interpolation between the two neighbor values,
with 0 being right in the middle.

Reference anchor: `bpy.ops.graph.blend_to_neighbor`. ^rst-93355f1211ce736d

### Blend to Neighbor

Section anchor. ^rst-2339d6cd85998ec0

**UI reference**
:Menu:      **Key → Blend → Blend to Neighbor**
Moves each selected keyframe towards the value of the left or right neighbor by a certain percentage.

**Blend**
When negative, each keyframe moves *Blend* percent to the value of the left neighbor.

When positive, they move to the right neighbor.

When zero, they keep their original values.

Reference anchor: `bpy.ops.graph.blend_to_default`. ^rst-840b237bc78d27b6

### Blend to Default Value

Section anchor. ^rst-ddc1127baaee498a

**UI reference**
:Menu:      **Key → Blend → Blend to Default Value**
Moves the selected keyframes towards the property's default value by a certain percentage.

**Factor**
How much to change the keyframes' values, going from 0 (no change) to 1 (reset to the default value).

**See also**
The [Reset to Default](../../../interface/controls/buttons/menus.md#^rst-a1a744f9d31ef7fa) operator resets
any property to its default value without the need of keyframing.

Reference anchor: `bpy.ops.graph.ease`. ^rst-3409768ae9cdd6fa

### Ease

Section anchor. ^rst-c6093c0bf2fb70e4

**UI reference**
:Menu:      **Key → Blend → Ease**
Makes the selected keyframes follow an S-curve. While the slider is visible (so after activating
the operator but before confirming with **LMB**), you can press **Tab** to toggle which
of the following settings to edit:

**Curve Bend**
A negative value gives more weight to the left side, while a positive value gives more weight
to the right. A value of 0 results in a balanced curve.

**Sharpness**
A low value results in an almost straight diagonal line, while a high value results in a steep
rise/drop in the curve.

Reference anchor: `bpy.ops.graph.blend_offset`. ^rst-f2d7912bf0ec9405

### Blend Offset

Section anchor. ^rst-d104340d837aa04b

**UI reference**
:Menu:      **Key → Blend → Blend Offset**
Moves the selected keyframes up or down -- all by the same amount -- until the first/last one matches
the left/right neighbor.

**Offset Factor**
At -1, the first selected key gets aligned to its left neighbor.

At 1, the last selected key gets aligned to its right neighbor.

At 0, nothing changes.

Reference anchor: `bpy.ops.graph.blend_to_ease`. ^rst-2c92821b7e4a867e

### Blend to Ease

Section anchor. ^rst-9d3e9f702629aa85

**UI reference**
:Menu:      **Key → Blend → Blend to Ease**
Blends the selected keys to either an "ease in" or an "ease out" curve.

**Blend**
At -1, the keys will follow an "ease in" curve, with small value changes in the beginning
and large changes towards the end.

At 1, the keys will follow an "ease out" curve, with large value changes in the beginning
and small changes towards the end.

At 0, nothing changes.

Reference anchor: `bpy.ops.graph.match_slope`. ^rst-ea25adda919283b3

### Match Slope

Section anchor. ^rst-dcf626275e1dac68

**UI reference**
:Menu:      **Key → Blend → Match Slope**
Blends the selected keys towards a straight line going through two keys just outside the current selection.

**Factor**
Negative values use the two keys to the left of the selection.

Positive values use the keys to the right.

At zero, nothing changes.

Reference anchor: `bpy.ops.graph.push_pull`. ^rst-f30debbfcd707a20

### Push Pull

Section anchor. ^rst-5cdbf43a4fd1df1a

**UI reference**
:Menu:      **Key → Blend → Push Pull**
Moves the selected keys towards, or away from, the straight line going through the first and last
selected key.

**Factor**
At 0, the keys will lie on the straight line.

At 1, they keep their original values.

At 2, each key's value will be twice as far from the straight line as before.

Reference anchor: `bpy.ops.graph.shear`. ^rst-08c77465f6f1bd4c

### Shear Keys

Section anchor. ^rst-5a964c4ee7b0fb9e

**UI reference**
:Menu:      **Key → Blend → Shear Keys**
Shears the selected keyframes -- that is, changes their value by an amount that increases
as they get further away in time from a reference keyframe. By default, this reference keyframe
is the leftmost selected one, but you can instead use the rightmost one by pressing **D**.

**Shear Factor**
How much to shear. Negative values move keyframes downwards, while positive ones move them up.
**Direction**
Whether to use the leftmost or the rightmost selected keyframe as a reference.

Reference anchor: `bpy.ops.graph.scale_average`. ^rst-176e8345c05ea78a

### Scale Average

Section anchor. ^rst-7229978fa51a2fe9

**UI reference**
:Menu:      **Key → Blend → Scale Average**
Scales the selected keyframes vertically, using their average value as the pivot.

**Factor**
At 0, the keyframes will all have the average value.

At 1, they keep their original values.

At 2, each keyframe's value will be twice as far from the average as before.

Reference anchor: `bpy.ops.graph.scale_from_neighbor`. ^rst-f9da847f14f43285

### Scale from Neighbor

Section anchor. ^rst-3d685812b599c0ee

**UI reference**
:Menu:      **Key → Blend → Scale from Neighbor**
Scales the selected keyframes vertically, using a keyframe just outside the selection as
the pivot. By default, this is the neighbor to the left of the selection,
but you can instead use the right one by pressing **D**.

**Factor**
The scale factor to apply.
**Reference Key**
Whether to use the left or right neighbor as the pivot.

Reference anchor: `bpy.ops.graph.time_offset`. ^rst-2c50bb7aafc12dbd

### Time Offset

Section anchor. ^rst-7251fdea453b9b4a

**UI reference**
:Menu:      **Key → Blend → Time Offset**
Shifts the values of the selected keyframes so that the resulting F-Curve appears to move in time.
Works best with dense keyframes.

As the curve leaves the selected keyframes' time range on one end, it wraps back in on the other,
offset vertically so that the ends connect and there is no jump.

**Frame Offset**
By how many frames to shift the F-Curve. The slider is limited to the range -10 ... 10,
but you can type larger numbers too.

## Smooth

Section anchor. ^rst-4b767ef7769d38ab

**UI reference**
:Menu:      **Key → Smooth**
:Shortcut:  **Alt-S**
Reference anchor: `bpy.ops.graph.gaussian_smooth`. ^rst-fa8821bc0bb752ff

### Smooth (Gaussian)

Section anchor. ^rst-6468b98765657688

**UI reference**
:Menu:      **Key → Smooth → Smooth (Gaussian)**
Smooths the selected keyframes using a Gaussian kernel. Click the menu item, move the mouse left or right to
adjust the strength, and click **LMB** to confirm (or **RMB** to cancel).

**Factor**
How strongly the smoothing should be applied.

**Sigma**
The shape of the Gaussian distribution. Lower values mean a sharper curve, giving keys that are close to each
other more weight. A high value behaves like a simple average filter.

**Filter Width**
A wider filter looks at more keyframes, producing a smoother result.
At a width of 1, the filter only looks at the keyframes to the immediate left and right for a weighted average.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_graph-editor_gaussian_smooth.jpg).
F-Curve after applying the Gaussian Smooth with the original curve overlaid.

Reference anchor: `bpy.ops.graph.smooth`. ^rst-b9b392e767e2266b

### Smooth (Legacy)

Section anchor. ^rst-567d027eb969a57a

**UI reference**
:Menu:      **Key → Smooth → Smooth (Legacy)**
:Shortcut:  **Alt-O**
There is also an option to smooth the selected curves, but beware: its algorithm seems to be
to halve the distance between each keyframe and the average linear value of the curve,
which gives quite a strong smoothing! Note that the first and last keys
seem to be never modified by this tool.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_graph-editor_fcurves_editing_clean1.png).
F-Curve before smoothing.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_graph-editor_fcurves_editing_smooth.png).
F-Curve after smoothing.

### Butterworth Smooth

Section anchor. ^rst-1f73b2494c3789a0

**UI reference**
:Menu:      **Key → Smooth → Butterworth Smooth**
Smooth the selected keyframes using a Butterworth filter. Click the menu item,
move the mouse left or right to adjust the frequency,
and click **LMB** to confirm (or **RMB** to cancel).

This filter is ideal for smoothing large amounts of data because it preserves the peaks
of the animation. The downside is that it can introduce a ripple effect when the key
values change rapidly.

**Frequency Cutoff**
The lower the value, the smoother the curve. There is an implicit maximum at which
the value no longer changes the curve, which is at half the sample rate. The sample
rate in this case is the scene frame rate multiplied by the **Samples per Frame** of this operator.
**Filter order**
Higher values mean the frequency cutoff is steeper.
**Samples per Frame**
Before the filter is applied, the curve is resampled at this interval to avoid errors when there
are uneven spaces between frames. If keys are on subframes, e.g. a 60fps file in a 30fps scene,
increase this value to 2.
**Blend**
A value between 0 and 1 for blending between the original curve and the smoothed one.
**Blend In/Out**
The number of frames at the start and end for which to blend between the original and smoothed curve.
This can help reduce jumps in the animation at the selection border. At value 1, it only locks the first and
last frames of the selection to their original values.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/graph_editor/fcurves/editing.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/graph_editor/fcurves/editing.html)
