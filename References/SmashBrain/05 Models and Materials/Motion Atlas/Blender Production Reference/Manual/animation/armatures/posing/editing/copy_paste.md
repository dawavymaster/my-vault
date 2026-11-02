---
title: "Copy/Paste Pose"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: animation/armatures/posing/editing/copy_paste.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/posing/editing/copy_paste.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/posing/editing/copy_paste.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

# Copy/Paste Pose

Section anchor. ^rst-80f7fe15bda0ab02

Blender allows poses to be copied between armatures using a temporary pose buffer.
Poses can be pasted normally or mirrored across the X axis.

Reference anchor: `bpy.ops.pose.copy`. ^rst-9c3f125202c65832

## Copy Pose

Section anchor. ^rst-8a959eceaa705dea

**UI reference**
:Mode:      Pose Mode
:Menu:      **Pose → Copy Pose**
:Shortcut:  **Ctrl-C**
Copies the pose of the selected bones to the pose buffer.
Only selected bones are included, allowing individual parts of a pose to be copied.

Reference anchor: `bpy.ops.pose.paste`. ^rst-d96c0d60031043f9

## Paste Pose

Section anchor. ^rst-91f69d1bb4e3b0d1

**UI reference**
:Mode:      Pose Mode
:Menu:      **Pose → Paste Pose**
:Shortcut:  **Ctrl-V**
Applies the transforms stored in the pose buffer to bones in the active armature.
Bones are matched by name, so only bones with corresponding names are affected.

**Flipped on X-Axis**
Mirrors the pasted pose across the X axis.
This is useful for transferring poses between opposite sides of an armature,
such as from the left arm to the right arm.
**On Selected Only**
Applies the stored pose only to selected bones.
When disabled, all bones with matching names can be affected, regardless of selection.
**Factor**
Blends between the current pose and the pasted pose.
A value of 0 leaves the current pose unchanged, while a value of 1 fully applies the pasted pose.
Values in between produce a blend of the two poses.

## Paste Pose Flipped

Section anchor. ^rst-3652c14f6e236a96

**UI reference**
:Mode:      Pose Mode
:Menu:      **Pose → Paste Pose Flipped**
:Shortcut:  **Shift-Ctrl-V**
Pastes the buffered pose with the *Flipped on X-Axis* option enabled,
mirroring the pose across the X axis.

## How Copy/Paste Works

Section anchor. ^rst-4cf6a0a2a428b6db

The pose buffer has the following characteristics:

- The buffer is shared across the entire [Blender Session](../../../../glossary/index.md#^rst-31d4c714ada05ae2),
allowing poses to be copied between armatures, scenes, and blend-files.
However, the buffer is not saved and is cleared when Blender closes.
- Only one pose can be stored in the buffer at a time.
Copying another pose replaces the previous contents.
- Only selected bones are copied, but bone selection is ignored when pasting.
Instead, the copied transforms are applied to bones with matching names.
- The copied transforms include each bone's location, rotation, and scale
relative to its own space.

Because transforms are stored in each bone's local space, the resulting pose
may differ from the original depending on:

- The rest position of the bones.
- The current pose of their parent bones.

## Examples

Section anchor. ^rst-28fff503320dc88f

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_posing_editing_copy-paste_examples-1.png).
The rest position of the original armature.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_posing_editing_copy-paste_examples-2.png).
The rest position of the destination armature.

**Table: Examples of pose copy/paste. — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_posing_editing_copy-paste_examples-3.png).
The first copied pose (only two bones are selected and copied).

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_posing_editing_copy-paste_examples-4.png).
The pose pasted onto the destination armature.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_posing_editing_copy-paste_examples-5.png).
The mirrored pose pasted onto the destination armature.

**Row 2**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_posing_editing_copy-paste_examples-6.png).
The same pose is copied, this time with all bones selected.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_posing_editing_copy-paste_examples-7.png).
The pose pasted onto the destination armature.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_posing_editing_copy-paste_examples-8.png).
The mirrored pose pasted onto the destination armature.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/posing/editing/copy_paste.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/animation/armatures/posing/editing/copy_paste.html)
