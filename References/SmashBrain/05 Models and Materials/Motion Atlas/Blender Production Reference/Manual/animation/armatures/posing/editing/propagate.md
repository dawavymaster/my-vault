---
title: "Propagate"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: animation/armatures/posing/editing/propagate.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/posing/editing/propagate.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/posing/editing/propagate.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.ops.pose.propagate`. ^rst-7b072b98a23123d9

# Propagate

Section anchor. ^rst-8789bf7e9f4a871e

**UI reference**
:Mode:      Pose Mode
:Menu:      **Pose → Propagate**
:Shortcut:  **Alt-P**
The Propagate tool copies the pose of the selected bones on the current frame over
to the keyframes delimited by the *Termination Mode*.
It automates the process of copying and pasting.

**Termination Mode**
Modes which determine how it decides when to stop overwriting keyframes.

**To Next Keyframe**
Simply copies the pose to the first keyframe after (but not including any keyframe on) the current frame.
**To Last Keyframe**
Will simply replace the last keyframe (i.e. making action cyclic).
**Before Frame**
To all keyframes between current frame and the *End frame* option.
This option is best suited for use from scripts due to the difficulties in setting this frame value,
though it is possible to set this manually
via the [bpy.ops.screen.redo_last](../../../../interface/undo_redo.md#^rst-aef268894086f8e8) panel if necessary.
**Before Last Keyframe**
To all keyframes from current frame until no more are found.
**On Selected Keyframes**
Will apply the pose of the selected bones to all selected keyframes.
**On Selected Markers**
To all keyframes occurring on frames with Scene Markers after the current frame.
**End Frame**
Defines the upper-bound for the frame range within which keyframes
will be affected (with the lower bound being the current frame).

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/posing/editing/propagate.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/animation/armatures/posing/editing/propagate.html)
