---
title: "Animation"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: scene_layout/object/editing/animation.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/editing/animation.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/editing/animation.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Animation

Section anchor. ^rst-86ea946cfb4e4f1d

Reference anchor: `bpy.ops.anim.rotation_mode_convert`. ^rst-2659c869c8801eda

## Convert Rotation Mode

Section anchor. ^rst-a30f5b2cc4379cfc

**UI reference**
:Mode:      Object Mode, Pose Mode
:Menu:      **Object → Animation → Convert Rotation Mode**,
**Pose → Animation → Convert Rotation Mode**
- :Shortcut:  **Ctrl-R** **Pose Mode**

Converts the rotation animation of the selected objects or pose bones from one
[rotation mode](../../../advanced/appendices/rotations.md)
to another while preserving the evaluated orientation over time.

Unlike simply changing the [rotation mode](../properties/transforms.md#^rst-92466205fa6b7428) property,
this operator converts the existing animation curves so that the animated motion
is maintained as closely as possible in the new rotation representation.

### Options
**Rotation Mode**
The rotation mode to convert the animation to.

**Bake**
Inserts a keyframe on every frame before converting the animation.

This preserves the evaluated motion more accurately when converting between
rotation modes, at the cost of creating additional keyframes.

**Note**
- The converted animation is always fully keyed for the destination rotation
mode, even if only some rotation channels were originally keyed.
- Interpolation between keyframes may change after conversion. This is expected,
as different rotation modes represent rotations differently.
- Keyframe types are preserved when possible.
- Animation is converted in all actions associated with the selected object or pose bones.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/editing/animation.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/scene_layout/object/editing/animation.html)
