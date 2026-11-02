---
title: "Goal"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: physics/soft_body/settings/goal.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/soft_body/settings/goal.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/soft_body/settings/goal.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.SoftBodySettings.use_goal`. ^rst-76d8f43dad379b37

# Goal

Section anchor. ^rst-c01ac649325d8b98

**UI reference**
:Panel:     **Physics → Soft Body → Goal**
Enabling this tells Blender to use the motion from animations
(F-Curves, armatures, parents, lattices, etc.) in the simulation.
The "goal" is the desired end position for vertices based on this animation.

See [exterior forces](../forces/exterior.md#^rst-aa5e6426120e43e2) for details.

Reference anchor: `bpy.types.SoftBodySettings.vertex_group_goal`. ^rst-77da6fcd8a2787a6

**Vertex Group**
Use a vertex group to allow per-vertex goal weights (multiplied by the *Default* goal).

## Settings

Section anchor. ^rst-e7d591de4b9d3617

Reference anchor: `bpy.types.SoftBodySettings.goal_spring`. ^rst-c967553778b4d2dd

**Stiffness**
The spring stiffness for *Goal*. A low value creates very weak springs
(more flexible "attachment" to the goal), a high value creates a strong spring
(a stiffer "attachment" to the goal).

Reference anchor: `bpy.types.SoftBodySettings.goal_friction`. ^rst-028302fd11230039

**Damping**
The friction coefficient for *Goal*. Higher values give damping of the spring effect (little jiggle),
and the movement will soon come to an end.

## Strengths

Section anchor. ^rst-491038567628d6fd

Reference anchor: `bpy.types.SoftBodySettings.goal_default`. ^rst-72d0890b2217884b

**Default**
Goal weight/strength for all vertices when no *Vertex Group* is assigned.
If you use a vertex group the weight of a vertex defines its goal.

Reference anchor: `bpy.types.SoftBodySettings.goal_min`. ^rst-287c70fd4d58e8ae

Reference anchor: `bpy.types.SoftBodySettings.goal_max`. ^rst-a5ae96bde71473bf

**Min/Max**
When you use a vertex group, you can use the *Minimum* and *Maximum* to fine-tune (clamp) the weight values.
The lowest vertex weight will become *Minimum*, the highest value becomes *Maximum*.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/soft_body/settings/goal.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/physics/soft_body/settings/goal.html)
