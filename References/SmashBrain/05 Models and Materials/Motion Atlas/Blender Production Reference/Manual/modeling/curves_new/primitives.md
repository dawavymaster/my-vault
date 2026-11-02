---
title: "Curve Primitives"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/curves_new/primitives.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/curves_new/primitives.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/curves_new/primitives.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

Reference anchor: `bpy.ops.curves.add`. ^rst-9ac6b1b1adb469d4

# Curve Primitives

Section anchor. ^rst-f78ec620456b6e24

Reference anchor: `bpy.ops.object.curves_empty_hair_add`. ^rst-bc43d20fa8816ea2

## Empty Hair

Section anchor. ^rst-e1472325f438db43

Adds an empty high-performance curves object and automatically:

- Assigns the active object as the [Surface](../../sculpt_paint/curves_sculpting/introduction.md).
- Set the surface object as the parent of the new object.
- Adds a Geometry Nodes modifier to deform the curves on the surface.

## Fur

Section anchor. ^rst-658d4ddca3753e0d

Adds a fur setup to the selected objects.
The fur setup is based on [Geometry Nodes](../geometry_nodes/index.md) and built with
[Hair Node Groups](../geometry_nodes/hair/index.md) that come with Blender as bundled assets.

See [bpy.ops.object.quick_fur](../../physics/introduction.md#^rst-2498bce42008a81b) for more information.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/curves_new/primitives.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/curves_new/primitives.html)
