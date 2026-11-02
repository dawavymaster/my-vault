---
title: "Randomize"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: scene_layout/object/editing/transform/randomize.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/editing/transform/randomize.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/editing/transform/randomize.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.ops.object.randomize_transform`. ^rst-7f821b9cb76b919f

# Randomize

Section anchor. ^rst-d6cf8e3f90efcadf

**UI reference**
:Mode:      Object Mode and Edit Mode
:Menu:      **Object → Transform → Randomize Transform**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/scene-layout_object_editing_transform_randomize_panel.png).
> Figure option: :figwidth: 180px
> Figure option: :align: right
Randomize transform options.

This tool randomizes the move, rotate, and scale values to an object or multiple objects.
When applied on multiple objects, each object gets its own seed value,
and will get different transform results from the rest.

### Options
**Random Seed**
The random seed is an offset to the randomized transformation.
A different seed will produce a new result.
**Transform Delta**
Randomize [Delta Transform](../../properties/transforms.md#^rst-6428498e7145b6be)
values instead of regular transform.

**Randomize Location**
Randomize Location values.
**Location**
The maximum distances the objects can move along each axis.

**Randomize Rotation**
Randomize rotation values.
**Rotation**
The maximum angle the objects can rotate on each axis.

**Randomize Scale**
Randomize scale values.
**Scale Even**
Use the same scale for each axis.
**Scale**
The maximum scale randomization over each axis.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/editing/transform/randomize.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/scene_layout/object/editing/transform/randomize.html)
