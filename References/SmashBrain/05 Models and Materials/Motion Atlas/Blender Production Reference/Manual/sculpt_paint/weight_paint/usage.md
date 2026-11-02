---
title: "Using Vertex Groups"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: sculpt_paint/weight_paint/usage.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/weight_paint/usage.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/weight_paint/usage.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Using Vertex Groups

Section anchor. ^rst-e5a26621b7eee86f

Reference anchor: `weight-painting-bones`. ^rst-1748b9dfc2ae5f71

## Vertex Groups for Bones

Section anchor. ^rst-01e5c11ed430ac5e

This is one of the main uses of weight painting. While you can have Blender
generate the weights automatically (see the
[skinning section](../../animation/armatures/skinning/index.md)),
you may want to tweak them or even create them from scratch,
especially around joints.

The process is as follows:

1. Select the armature and bring it into *Pose Mode* by pressing **Ctrl-Tab**.
1. Make sure that **Edit → Lock Object Modes** is unchecked
    in the topbar.
1. Select the mesh and bring it into *Weight Paint Mode*.
1. Make sure that *Bone Selection* is checked in the 3D Viewport's header.
1. Select a bone using **Alt-LMB** (or **Shift-Ctrl-LMB**).
    This will activate the bone's vertex group and display its current weights on the mesh.
1. Paint weights for the bone using **LMB**.

**Note**
You can only select one bone at a time in this mode.

**Tip**
The bones are likely embedded inside the mesh, making them invisible and
unselectable. To get around this, you can enable [In Front](../../scene_layout/object/properties/display.md#^rst-fa5331ac889f2739)
for the armature.

If a bone doesn't have a vertex group yet when you start painting,
Blender will create one automatically.

If you have a symmetrical mesh and a symmetrical armature, you can use
[Mirror Vertex Groups](tool_settings/symmetry.md#^rst-d4bd286d78d16d93)
to automatically create vertex groups and weights for the other side.

## Vertex Groups for Particles

Section anchor. ^rst-bf198de3cbb60ad6

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_weight-paint_usage_particles.png).
> Figure option: :width: 320px
Weight painted particle emission.

By selecting vertex groups in the [Vertex Groups](../../physics/particles/emitter/vertex_groups.md)
panel of a [particle system](../../physics/particles/introduction.md)'s properties,
you can have different particle densities, hair lengths etc. across different areas of the mesh.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/weight_paint/usage.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/sculpt_paint/weight_paint/usage.html)
