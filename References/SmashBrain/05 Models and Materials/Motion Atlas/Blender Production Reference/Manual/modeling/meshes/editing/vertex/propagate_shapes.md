---
title: "Propagate to Shapes"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/editing/vertex/propagate_shapes.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/vertex/propagate_shapes.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/vertex/propagate_shapes.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.ops.mesh.shape_propagate_to_all`. ^rst-114a6ca94487db53

# Propagate to Shapes

Section anchor. ^rst-ab8e3fbb0aecffcd

**UI reference**
:Mode:      Edit Mode
:Menu:      **Vertex → Propagate to Shapes**
Applies the current positions of the selected vertices to all other
[shape keys](../../../../animation/shape_keys/introduction.md) on the object.
This allows edits made in *Edit Mode* to be consistently transferred across every shape key.

This is useful for:

- Correcting vertex positions that should be the same in all shape keys.
- Fixing topology issues or small modeling mistakes without manually editing each shape key.
- Ensuring consistent base structure across shape key variations.

**Warning**
- This action **overwrites** the affected vertex positions in all shape keys.
Use with caution if some shape keys require unique deformations for those vertices.
- It is generally best applied to structural corrections that must be shared
(e.g. moving an eyelid edge loop slightly higher in all expressions).

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/vertex/propagate_shapes.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/editing/vertex/propagate_shapes.html)
