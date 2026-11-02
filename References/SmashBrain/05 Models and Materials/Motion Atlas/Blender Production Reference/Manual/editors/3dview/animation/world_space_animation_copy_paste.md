---
title: "World Space Animation"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/3dview/animation/world_space_animation_copy_paste.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/animation/world_space_animation_copy_paste.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/animation/world_space_animation_copy_paste.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# World Space Animation

Section anchor. ^rst-1661d20bc173336d

Copy the [World Space](../../../glossary/index.md#^rst-9f14099ab2eea066) animation between selected objects or bones.
Any copied data is stored on disk in a temporary file so it is possible to copy paste between
different files.
The tool also works with multiple objects or bones at once. Blender will apply the
animation data in the correct order to preserve the world space.

**Matching Logic**
When working with multiple objects or bones,
Blender matches the animation data to an element based on the following rules.

  * Copy and paste to a single element: animation is just pasted.
  * Copy one element, paste to more than one: The same animation is pasted to all selected.
  * Copy more than one element, paste to one or more: The name between the pasted element
and the copied element has to match. Note that this still works between objects and bones
as long as they are named the same.

**UI reference**
:Panel:     **3D Viewport → Sidebar → Animation → World Space Animation**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/copy_world_space_anim-main.png).
> Figure option: :align: right
Reference anchor: `bpy.ops.anim.world_space_copy`. ^rst-c9457cb6084ce0a6

**Copy Playback Range**
Copies the animation of the selected Objects (in Object mode) or Bones (in Pose mode)
and stores it as a temporary file on disk. The range of frames copied is the current playback range.
That means if the [Preview Range](../../graph_editor/introduction.md#^rst-e95e36fee0cc9c51) is enabled it is used,
otherwise the scene range is used.

Reference anchor: `bpy.ops.anim.world_space_paste`. ^rst-3b9fdca99c46b136

**Paste**
Pastes the copied animation onto the selected Objects or Bones.
The matching logic described above is used to determine which data is pasted to what object or bone.
The keys are placed at the same frames that they were copied from.

**Paste at Playhead**
Same as *Paste* except that the keys are placed starting at the current
[Playhead](../../../animation/animation_editors.md#^rst-c2e94067d7b64f52) position. That allows creating a time offset when pasting.

## Limitations

Section anchor. ^rst-a7ed3064558325e6

Pasting a transform adjusts the Object/Bone's location, rotation, and
scale. This means that when copying a skewed transform, this skew is lost.

Pasting to Objects or Bones with constraints is not supported. It may not produce
the correct world space result.

Pasting animation always results in keys on every frame. Pasting animation only on frames where
the object or bone has existing keys is not yet supported.

when the rotation mode is animated, pasting world space animation will override all keys in the
baked range to be the value at the start of the range.

**Warning**
These tools are not compatible with [World Space Transform](copy_global_transform.md).
Data copied from one can not be pasted with the other.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/animation/world_space_animation_copy_paste.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/3dview/animation/world_space_animation_copy_paste.html)
