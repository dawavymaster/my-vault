---
title: "In-Betweens"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: animation/in_betweens.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/in_betweens.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/in_betweens.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../README.md) and [full license](../../LICENSE.txt).

# In-Betweens

Section anchor. ^rst-93a578f487cc092d

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_posing_editing_in-betweens_tools.png).
> Figure option: :align: right
In-Betweens Tools.

These tools create a new pose which is based on the keys surrounding the current frame.
This can help to quickly build up in-betweens from already existing key poses.

Reference anchor: `bpy.ops.pose.blend_with_rest`. ^rst-1c26e689cb056df4

## Blend Pose with Rest Pose

Section anchor. ^rst-fa13e52497552061

**UI reference**
:Mode:      Pose Mode and Object Mode
:Menu:      **Pose → Animation → In-Betweens → Blend Pose with Rest Pose**
:Menu:      **Object → Animation → In-Betweens → Blend Pose with Rest Pose**
*Blend with Rest Pose* linearly interpolates the current pose to the rest position.
When blending with a negative factor, the pose is moved away from the rest position.
Only one keyframe is needed for this tool unlike two for the other.

Reference anchor: `bpy.ops.pose.push`. ^rst-8652727623ec02f6

## Push Pose from Breakdown

Section anchor. ^rst-e6ec9ac6e50de66d

**UI reference**
:Mode:      Pose Mode and Object Mode
:Tool:      **Toolbar → In-Betweens Tools → Push**
:Menu:      **Pose → Animation → In-Betweens → Push Pose from Breakdown**
:Menu:      **Object → Animation → In-Betweens → Push Pose from Breakdown**
:Shortcut:  **Ctrl-E**
*Push Pose* interpolates the current pose away from the *linear interpolation between the surrounding keys*.
On your current frame, imagine a pose that is linearly interpolated from the surrounding keys.
That is the base pose that this tool interpolates away from.

Reference anchor: `bpy.ops.pose.relax`. ^rst-cb1e9a29e7ff09a7

## Relax Pose to Breakdown

Section anchor. ^rst-c0eeff5f9768eef8

**UI reference**
:Mode:      Pose Mode and Object Mode
:Tool:      **Toolbar → In-Betweens Tools → Relax**
:Menu:      **Pose → Animation → In-Betweens → Relax Pose to Breakdown**
:Menu:      **Object → Animation → In-Betweens → Relax Pose to Breakdown**
:Shortcut:  **Alt-E**
*Relax Pose* is the opposite of *Push Pose from Breakdown*.
Hence at full influence, the resulting pose will be identical to a linear interpolation
between the surrounding keys.

Reference anchor: `bpy.ops.pose.breakdown`. ^rst-32eb6e834bd4f44e

## Pose Breakdowner

Section anchor. ^rst-767446e75b935064

**UI reference**
:Mode:      Pose Mode and Object Mode
:Tool:      **Toolbar region → In-Betweens Tools → Breakdowner**
:Menu:      **Pose → Animation → In-Betweens → Pose Breakdowner**
:Menu:      **Object → Animation → In-Betweens → Pose Breakdowner**
:Shortcut:  **Shift-E**
Creates a suitable breakdown pose on the current frame.

The Breakdowner tool can be constrained to work on specific transforms and axes,
by pressing the following keys while the tool is active:

- **G**, **R**, **S**: move, rotate, scale
- **B**: Bendy bones
- **C**: custom properties
- **X**, **Y**, **Z**: to the corresponding axes

Reference anchor: `bpy.ops.pose.blend_to_neighbor`. ^rst-9a262b88c077da6b

## Blend to Neighbor

Section anchor. ^rst-130278354b181132

**UI reference**
:Mode:      Pose Mode and Object Mode
:Menu:      **Pose → Animation → In-Betweens → Blend to Neighbor**
:Menu:      **Object → Animation → In-Betweens → Blend to Neighbor**
:Shortcut:  **Shift-Alt-E**
Transitions the current pose with the neighboring keyframes in the timeline.
In order for this operator to work, there must be a keyframe before and after the current frame.

---

[Reference library index](../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/in_betweens.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/animation/in_betweens.html)
