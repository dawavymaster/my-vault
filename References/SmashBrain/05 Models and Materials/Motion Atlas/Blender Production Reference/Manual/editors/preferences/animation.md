---
title: "Animation"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/preferences/animation.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/preferences/animation.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/preferences/animation.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Animation

Section anchor. ^rst-86ea946cfb4e4f1d

The *Animation* section lets you manage settings related to [Animation](../../animation/index.md).
This includes how editors look and also some different tools properties.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_preferences_section_animation.webp).
Blender Preferences Animation section.

## Timeline

Section anchor. ^rst-d287e931375e09ea

Reference anchor: `bpy.types.PreferencesView.view2d_grid_spacing_min`. ^rst-2042054bedc4bd71

**Minimum Grid Spacing**
The minimum number of pixels between grid lines.

Reference anchor: `bpy.types.PreferencesView.timecode_style`. ^rst-3cdc713fa814541f

**Timecode Style**
Format of timecodes displayed when not displaying timing in terms of frames.

**:Minimal Info:**
Most compact representation, uses '+' as separator for sub-second frame numbers,
with left and right truncation of the timecode as necessary.
- :SMPTE (Full): Full SMPTE timecode (format is HH:MM:SS:FF).
**:SMPTE (Compact):**
SMPTE timecode showing minutes, seconds, and frames only
-- hours are also shown if necessary, but not by default.
**:Compact with Decimals:**
Similar to SMPTE (Compact), except that the decimal part of the second is shown instead of frames.
- :Only Seconds: Direct conversion of frame numbers to seconds.

Reference anchor: `bpy.types.PreferencesView.view_frame_type`. ^rst-4e614a998935b559

**Zoom to Frame Type**
Defines what time range (around the cursor) will be displayed
when the *View Frame* **Numpad0** is performed.

**:Keep Range:**
The currently displayed time range is preserved.
**:Seconds:**
The number of seconds specified in the *Zoom Seconds* field will be shown around the cursor.
**:Keyframes:**
The number of animation keyframes defined in the *Zoom Keyframes* field will be shown around the cursor.

### Advanced

Section anchor. ^rst-b3fd55a306ef6508

Reference anchor: `bpy.types.PreferencesEdit.use_negative_frames`. ^rst-aa116521b1fe7aef

**Allow Negative Frame**
Playback and animations can occur during negative frame ranges.

**Warning**
Negative frames can cause issues with audio playback and exporters.

## Keyframes

Section anchor. ^rst-9342ceb04a50d930

These settings control [Keyframes](../../animation/keyframes/index.md)
which are the building blocks for animations.

Reference anchor: `bpy.types.PreferencesEdit.key_insert_channels`. ^rst-8637e5798b0c7153

**Default Key Channels**
Which channels to insert keys at when no keying set is active.

- :Location: Insert keyframes for an object's [Location](../../scene_layout/object/properties/transforms.md#^rst-2c0c5d9f6f19e062).
- :Rotation: Insert keyframes for an object's [Rotation](../../scene_layout/object/properties/transforms.md#^rst-4cfc302f86bb35d2).
- :Scale: Insert keyframes for an object's [Scale](../../scene_layout/object/properties/transforms.md#^rst-893b38156acba85c).
- :Rotation Mode: Insert keyframes for an object's [Rotation Mode](../../scene_layout/object/properties/transforms.md#^rst-92466205fa6b7428).
- :Custom Properties: Insert keyframes for [Custom Properties](../../files/custom_properties.md).

Reference anchor: `bpy.types.PreferencesEdit.use_keyframe_insert_needed`. ^rst-76bdaecafbb0616f

Reference anchor: `bpy.types.PreferencesEdit.use_auto_keyframe_insert_needed`. ^rst-c44df7616c960fea

**Only Insert Needed**
This will only insert keyframes if the value of the property is different.

- :Manual: When keying manually, skip inserting keys that don't affect the animation.
- :Auto: Auto-Keying will skip inserting keys that don't affect the animation.

Reference anchor: `bpy.types.PreferencesEdit.use_visual_keying`. ^rst-3be6875f90cbc3d6

**Keyframing -- Visual Keying**
When an object is using constraints, the object property value does not actually change.
*Visual Keying* will add keyframes to the object property,
with a value based on the visual transformation from the constraint.

Reference anchor: `bpy.types.PreferencesEdit.use_auto_keying`. ^rst-8043cb684cb626e6

**Auto-Keyframing**
**Enable in New Scenes**
Enables *Auto Keyframe* by default for new scenes.

Reference anchor: `bpy.types.PreferencesEdit.use_auto_keying_warning`. ^rst-4758437dc51ad8bf

**Show Warning**
Displays a warning at the top right of the *3D Viewport*, when moving objects, if *Auto Keyframe* is on.

Reference anchor: `bpy.types.PreferencesEdit.use_keyframe_insert_available`. ^rst-e253d8c039dcd27c

**Only Insert Available**
This will only add keyframes to channels of F-Curves that already exist.

**See also**
Learn more about [Auto-Keyframing](../../animation/animation_editors.md#^rst-031ea3799e35cbd1).

## F-Curves

Section anchor. ^rst-d97c63899b37edba

These settings control how [F-Curves](../graph_editor/fcurves/index.md)
look and their default behavior.

Reference anchor: `bpy.types.PreferencesEdit.fcurve_unselected_alpha`. ^rst-8e2a4fab8def0be2

**Unselected Opacity**
Controls the opacity of unselected [F-Curves](../graph_editor/fcurves/index.md) against
the background of the Graph Editor.

Reference anchor: `bpy.types.PreferencesEdit.fcurve_new_auto_smoothing`. ^rst-2ed6f87b3ef9f12e

**Default Smoothing Mode**
Controls the behavior of [automatic curve handles](../graph_editor/fcurves/properties.md#^rst-8339f611ce5b3fd2)
for newly created F-Curves.

Reference anchor: `bpy.types.PreferencesEdit.keyframe_new_interpolation_type`. ^rst-7ac22f871ee2336c

**Default Interpolation**
Controls the default [Interpolation](../graph_editor/fcurves/properties.md#^rst-b9a668cb50516849)
for newly created keyframes.

Reference anchor: `bpy.types.PreferencesEdit.keyframe_new_handle_type`. ^rst-4281a6f7e20e629c

**Default Handles**
Controls the default [Handle](../graph_editor/fcurves/properties.md#^rst-8339f611ce5b3fd2) for newly created F-Curves.

Reference anchor: `bpy.types.PreferencesEdit.use_insertkey_xyz_to_rgb`. ^rst-8dfc24feada33bc5

**XYZ to RGB**
Color for X, Y, or Z animation curves (location, scale or rotation)
is the same as the color for the X, Y, and Z axis.

Reference anchor: `bpy.types.PreferencesEdit.use_anim_channel_group_colors`. ^rst-a65f040cb7b5a191

**Channel Group Colors**
Display groups and channels with colors matching their corresponding groups.

Reference anchor: `bpy.types.PreferencesEdit.show_only_selected_curve_keyframes`. ^rst-656c944bdb421c1b

**Only Show Selected F-Curve Keyframes**
Only shows the keyframes markers on the selected curves.

Reference anchor: `bpy.types.PreferencesEdit.use_fcurve_high_quality_drawing`. ^rst-5c3a1c3675ca28dc

**F-Curve High Quality Drawing**
Display F-Curves using [Anti-Aliasing](../../glossary/index.md#^rst-405bd1c1aae40c90) and other effects (disable for a better performance).

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/preferences/animation.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/preferences/animation.html)
