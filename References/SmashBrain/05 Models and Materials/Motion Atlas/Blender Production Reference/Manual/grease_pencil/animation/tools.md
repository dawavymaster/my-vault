---
title: "Animation Tools"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: grease_pencil/animation/tools.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/animation/tools.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/animation/tools.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Animation Tools

Section anchor. ^rst-2d8fa08ab01562c2

Reference anchor: `bpy.ops.grease_pencil.insert_blank_frame`. ^rst-90d2e17f35cd2b7d

## Insert Blank Keyframe (Active Layer)

Section anchor. ^rst-0b416084e42b6949

**UI reference**
:Mode:      Draw Mode, Edit Mode, Sculpt Mode
:Menu:      **Stroke → Animation → Insert Blank Keyframe (Active Layer)**
:Shortcut:  **Shift-I**
Add a new blank keyframe to the active layer at the current frame.
If there is already a keyframe at the current frame,
a new blank keyframe will be added on the next frame.

**All Layers**
When enabled, Blank keyframe will be created on all layers, not only the active one.

**Duration**
The number of blank frames to insert.

## Insert Blank Keyframe (All Layers)

Section anchor. ^rst-59e7c4813adf893b

**UI reference**
:Mode:      Draw Mode, Edit Mode, Sculpt Mode
:Menu:      **Stroke → Animation → Insert Blank Keyframe (All Layers)**
Same as [bpy.ops.grease_pencil.insert_blank_frame](tools.md#^rst-90d2e17f35cd2b7d) but *All Layers* is enabled by default.

Reference anchor: `bpy.ops.grease_pencil.frame_duplicate`. ^rst-f1dfb8a534b495d5

## Duplicate Active Keyframe (Active Layer)

Section anchor. ^rst-685c9f62ba5bc7a1

**UI reference**
:Mode:      Draw Mode, Edit Mode, Sculpt Mode
:Menu:      **Stroke → Animation → Duplicate Active Keyframe (Active Layer)**
Duplicates the strokes on the last keyframe by copying them to the current frame.

**Mode**
Pick which layers to duplicate.

- :Active: Duplicate only the active layer.
- :All: Duplicate all the layers.

## Duplicate Active Keyframe (All Layers)

Section anchor. ^rst-dbd12e067ad3815b

**UI reference**
:Mode:      Draw Mode, Edit Mode, Sculpt Mode
:Menu:      **Stroke → Animation → Duplicate Active Keyframe (All Layers)**
Same as [bpy.ops.grease_pencil.frame_duplicate](tools.md#^rst-f1dfb8a534b495d5) but the *Mode* is set to *All* by default.

Reference anchor: `bpy.ops.grease_pencil.delete_frame`. ^rst-2873538d6989ff29

## Delete Active Keyframe (Active Layer)

Section anchor. ^rst-ca529f72278d88f1

**UI reference**
:Mode:      Draw Mode, Edit Mode, Sculpt Mode
:Menu:      **Stroke → Animation → Delete Active Keyframe (Active Layer)**
:Shortcut:  **Alt-I**
Deletes the last keyframe in the Dope Sheet or the current keyframe if you are on one.

**Type**
Pick which layer to delete keyframes.

- :Active Frame: Deletes current frame in the active layer.
- :All Active Frames: Delete active frames for all layers.

## Delete Active Keyframe (All Layers)

Section anchor. ^rst-d48d76dc7bb9a4c1

**UI reference**
:Mode:      Draw Mode, Edit Mode, Sculpt Mode
:Menu:      **Stroke → Animation → Delete Active Keyframes (All Layers)**
:Shortcut:  **Shift-Delete**
Same as [bpy.ops.grease_pencil.frame_duplicate](tools.md#^rst-f1dfb8a534b495d5) but the *Type* is set to *All Active Frames* by default.

Reference anchor: `bpy.ops.grease_pencil.interpolate_sequence`. ^rst-e86b689cb5ee042d

## Interpolate Sequence

Section anchor. ^rst-3abefe8b9ce10e33

**UI reference**
:Mode:      Draw Mode, Edit Mode
:Menu:      **Grease Pencil → Interpolate Sequence**
:Shortcut:  **Shift-Ctrl-E**
Interpolate strokes between the previous and next keyframe by adding *multiple* keyframes.
A breakdown keyframe will be added on every frame between the previous and next keyframe.

**Step**
Number of frames between generated interpolated frames.
**Layer**
Layers included in the interpolation.
**Exclude Break Downs**
Exclude existing Breakdowns keyframes as interpolation extremes.
**Flip Mode**
Invert destination stroke to match start and end with source stroke.
**Smooth**
Amount of smoothing to apply to interpolated strokes, to reduce jitter/noise.
**Iterations**
Number of times to smooth newly created strokes.
**Type**
Interpolation method to use the next time *Interpolate Sequence* is run.

Reference anchor: `bpy.ops.grease_pencil.bake_grease_pencil_animation`. ^rst-deb3dae51654ec69

## Bake Object Transform to Grease Pencil

Section anchor. ^rst-52651bc3df60b25e

**UI reference**
:Editor:    3D Viewport
:Mode:      Object Mode
:Menu:      **Object → Animation → Bake Object Transform to Grease Pencil**
Applies all transform animation at Object level within a selected frame range to Grease Pencil object keyframes.

**Start Frame, End Frame**
Start/End frame for the baking process.
**Step**
Frame steps for the baking process.
**Only Selected Keyframes**
Convert only the selected keyframes.
**Target Frame**
Target destination frame for the baked animation.
**Projection Type**
Sets the projection type to use for the converted strokes.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/animation/tools.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/grease_pencil/animation/tools.html)
