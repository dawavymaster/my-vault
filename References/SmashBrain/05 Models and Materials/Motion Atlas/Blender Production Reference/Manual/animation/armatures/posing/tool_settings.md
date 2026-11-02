---
title: "Tool Settings"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: animation/armatures/posing/tool_settings.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/posing/tool_settings.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/posing/tool_settings.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Tool Settings

Section anchor. ^rst-0232aef2240cd447

## Pose Options

Section anchor. ^rst-7390a067fab66672

Reference anchor: `bpy.types.Pose.use_auto_ik`. ^rst-4cf6852b0c37fce3

### Auto IK

Section anchor. ^rst-42ed2fb46f4a9dfb

**UI reference**
:Mode:      Pose Mode
:Panel:     **Sidebar → Tool → Pose Options → Auto IK**
Automatic IK is a tool for quick posing, when enabled, translating a bone will activate
inverse kinematics and rotate the parent bone, and the parent's parent, and so on, to
follow the selected bone. The IK chain can only extend from a child to a parent bone
if the child is *connected* to it. If the root bone of the connected chain is selected,
the IK will instead extend through the selected bone's *children*, allowing movement of
the selected bone while the child at the tip of the connected chain is pinned in place.

While moving bones, the length of the chain (the number of affected bones)
can be increased or decreased using keyboard hotkeys.
Pressing **PageUp** will increase in chain length by one
and **PageDown** decreases the length by one.
The chain length can also be controlled with **WheelUp** or **WheelDown**.

The initial chain length is 0, which effectively means follow
the connections to parent bones as far as possible, with no length limit.
So pressing increasing the chain length the first time sets the length to 1 (move only the selected bone),
and at this point, decreasing the length point sets it back to 0 (unlimited) again.
Thus, you have to increase the chain length *more than once* from the initial state
to set a finite chain length greater than 1.

This is a more limited feature than using an IK constraint,
which can be configured, but it can be useful for quick posing.

Reference anchor: `bpy.types.Pose.use_mirror_x`. ^rst-a9936f1be436792f

### X-Axis Mirror

Section anchor. ^rst-1a5dc35dcdc928fc

**UI reference**
:Mode:      Edit and Pose Mode
:Panel:     **Sidebar → Tool → Options → X-Axis Mirror**
This option enables automatic mirroring of editing actions along the X axis.
You can enable this option in the **Tool tab → Options panel**,
while the armature is selected in *Edit Mode*.
When you have pairs of bones of the same name with just a different "side suffix"
(e.g. ".R"/".L", or "_right"/"_left" ...), once this option is enabled,
each time you transform (move, rotate, scale...) a bone,
its "other side" counterpart will be transformed accordingly,
through a symmetry along the armature local X axis.
As most rigs have at least one axis of symmetry (animals, humans, ...),
it is an easy way to keep the model symmetrical.

### Relative Mirror

Section anchor. ^rst-78ab849a89b6f35f

**UI reference**
:Mode:      Edit and Pose Mode
:Panel:     **Sidebar → Tool → Options → Relative Mirror**
Accounts for any relative transformations when using *X-Axis Mirror*.

**See also**
[Naming bones](../bones/editing/naming.md#^rst-747a684673c293ca).
## Known Limitations

Section anchor. ^rst-136d26e50aaea1c7

Relative Mirror is not supported with [Auto IK](tool_settings.md#^rst-42ed2fb46f4a9dfb) enabled.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/posing/tool_settings.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/animation/armatures/posing/tool_settings.html)
