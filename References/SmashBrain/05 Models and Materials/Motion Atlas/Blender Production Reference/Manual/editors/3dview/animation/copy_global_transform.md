---
title: "World Space Transform"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/3dview/animation/copy_global_transform.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/animation/copy_global_transform.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/animation/copy_global_transform.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# World Space Transform

Section anchor. ^rst-94f948af31f60cea

Copy and paste object and bone [World Space](../../../glossary/index.md#^rst-9f14099ab2eea066) transforms with ease.

When copying, the global ([World Space](../../../glossary/index.md#^rst-9f14099ab2eea066)) transform is placed on the clipboard.
This can then be pasted onto any object or bone, at the current frame or at another one.

**UI reference**
:Panel:     **3D Viewport → Sidebar → Animation → World Space Transform**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/copy_global_transform-main.webp).
> Figure option: :align: right
The figure on the right shows the main functionality of the Copy Global
Transform panel. The collapsed panels are described each in their own section
below.

Reference anchor: `bpy.ops.object.copy_global_transform`. ^rst-0307951e0a0962b6

**Copy**
Inspects the active Object (in Object mode) or Bone (in Pose mode) and places
its current global transform onto the clipboard as a matrix.

Reference anchor: `bpy.ops.object.paste_transform`. ^rst-4bdb35741613d8da

**Paste**
Takes the copied global transform and applies it to the active Object or Bone.
This is done by **adjusting its location, rotation, and scale properties**.

**Mirrored**
Same as 'Paste' above, but then mirrored relative to some other object or
bone. This can be useful, for example, to copy the foot position of one foot
to the other. See [copy-global-transform-mirror-options](copy_global_transform.md#^rst-5cb7c8f9cd2eda95) below.

**Paste to Selected Keys**
Paste as described above and additionally use auto-keying to update one or
more frames. The key selection is used to tell Blender *which frames* this
should happen on; it does not influence which parts of the transform are
keyed. *What* is keyed is determined by the active keying set.

**Paste and Bake**
Almost the same as *Paste to Selected Keys*. Instead of only pasting on the
selected keys, *Paste and Bake* will paste & auto-key on every frame between
the first and last selected keys.

Reference anchor: `copy-global-transform-mirror-options`. ^rst-5cb7c8f9cd2eda95

## Mirror

Section anchor. ^rst-43865c2196f26c59

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/copy_global_transform-mirror_options.webp).
> Figure option: :align: right
The copied transform can be mirrored relative to an object or a [Bone](../../../glossary/index.md#^rst-736466c83ee47015).
This requires choosing that object or bone first.

Reference anchor: `bpy.types.ToolSettings.anim_mirror_object`. ^rst-5d4591b4bb984a54

**Object**
This will just mirror relative to the chosen object.

Choosing an [Armature](../../../glossary/index.md#^rst-39e06164987ccc18) object as mirror object will show the bone
selector. You can use that to pick the bone to use as mirror. This will
always use the named bone on that specific armature object.

Reference anchor: `bpy.types.ToolSettings.anim_mirror_bone`. ^rst-9897d133a645a4bd

**Bone**
When you choose *no mirror object* at all, you can still choose a *bone
name*. This is used for mirroring against a bone in the *active armature*.
This can be useful to mirror bone transforms relative to the 'chest' bone
of the active character.

After pasting with 'Paste Mirrored', the mirror axes can be chosen in the
[redo panel](../../../interface/undo_redo.md#^rst-aef268894086f8e8).

Reference anchor: `bpy.ops.object.copy_relative_transform`. ^rst-d138b5c35ed34992

## Relative

Section anchor. ^rst-e962d7f9eb329602

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/copy_global_transform-relative.webp).
> Figure option: :align: right
The "Relative" panel has copy/paste buttons that work relative to a chosen
object. When copying, the world-space transform is determined, and then adjusted
to become relative to the world-space transform of the chosen object. When
pasting, this happens in reverse.

If no object is chosen, the copy/paste will happen relative to the active scene
camera. What is the active scene camera is determined for every action, so when
you paste it can be different from when you copied. This can help to keep an
object visually in the same place when switching cameras, or when switching
between scenes.

Reference anchor: `bpy.types.ToolSettings.anim_fix_to_cam`. ^rst-9845543bc46e5432

## Fix to Camera

Section anchor. ^rst-3c6ba9789b3f3875

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/copy_global_transform-fix_to_camera.webp).
> Figure option: :align: right
Also known as "bake to camera", this operator will ensure selected objects/bones
remain static (relative to the camera) on unkeyed frames.

This is done by generating new keys. These keys will be of [type 'Generated'](../../../animation/keyframes/introduction.md#^rst-5e9050e08f13ade5) so that it remains clear which keys were manually
created, and which were generated. This way the tool can be re-run to
re-generate the keys.

1. Ensure your animation is keyed using constant interpolation. If this is not
    the case yet, bake your animation (at least the transform channels). This
    tool does _not_ work with the ["Stepped" F-Curve modifier](../../graph_editor/fcurves/modifiers.md#^rst-fd1d44ea5fee0f6f)
1. Choose which of the Location/Rotation/Scale channels you want to fix to the
    camera. When unsure, make sure they are all checked.
1. Press the "Fix to Camera" button.

To undo the effect of the "Fix to Camera" operator, click on the trash bin
button. That will remove all the generated keys in either the scene range or the
frame range.

The tool operates on the scene frame range, or on the preview range if that is
active. Keys outside that range are ignored, both when fixing to the camera and
when removing generated keys.

**Warning**
This tool assumes that *all* keys with type 'Generated' are equal. It will
overwrite them (or remove them, depending on which button you press).

### Limitations

Section anchor. ^rst-5a50d40acc6c31a3

Pasting a transform adjusts the Object/Bone's location, rotation, and
scale. This means that when copying a skewed transform, this skew is lost.

If there are constraints on the Object/Bone, the resulting visual transformation
may not be the same as the pasted one. To give a concrete example: if you have a
constraint that adds a rotation, it will always add that rotation on top of the pasted transform.

**See also**
[Pose Library](../../../animation/armatures/posing/editing/pose_library.md) for a way to manage
and share entire poses.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/animation/copy_global_transform.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/3dview/animation/copy_global_transform.html)
