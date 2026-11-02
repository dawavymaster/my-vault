---
title: "Randomize"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/editing/mesh/transform/randomize.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/transform/randomize.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/transform/randomize.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../../README.md) and [full license](../../../../../../LICENSE.txt).

Reference anchor: `bpy.ops.transform.vertex_random`. ^rst-7da060648dc7dd8d

# Randomize

Section anchor. ^rst-d6cf8e3f90efcadf

**UI reference**
:Mode:      Edit Mode
:Menu:      **Mesh → Transform → Randomize**
Moves the selected vertices in random directions.

## Options

Section anchor. ^rst-3704ad8064961456

**Amount**
Maximum displacement distance for each vertex.
**Uniform**
How uniform the displacement distance should be. When 0, each vertex moves by a
random distance between 0 and *Amount*. When 1, all vertices move by a distance
of exactly *Amount*. The displacement direction stays random, however.
**Normal**
How close the displacement direction should be to each vertex normal.
When 0, the direction is completely random. When 1, the direction is always
equal to the normal or its opposite.
**Random Seed**
Different seeds will produce different random displacements.

**See also**
[Randomize](../../../../../scene_layout/object/editing/transform/randomize.md) in Object Mode

---

[Reference library index](../../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/transform/randomize.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/editing/mesh/transform/randomize.html)
