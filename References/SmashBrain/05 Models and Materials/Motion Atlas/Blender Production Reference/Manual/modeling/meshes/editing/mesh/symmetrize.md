---
title: "Symmetrize"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/editing/mesh/symmetrize.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/symmetrize.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/symmetrize.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.ops.mesh.symmetrize`. ^rst-4799f070d439ce16

# Symmetrize

Section anchor. ^rst-9ac0a51cc8869f2d

**UI reference**
:Mode:      Edit Mode
:Menu:      **Mesh → Symmetrize**
The *Symmetrize* operator is a quick way to make a mesh symmetrical.
It does the following:

1. Cuts the selected geometry at the [origin](../../../../scene_layout/object/origin.md)
    of the object using an infinite plane, much like
    [Bisect](bisect.md).
1. Deletes the geometry on one side of the plane.
1. Copies the geometry on the other side of the plane and mirrors it.
1. Merges the vertices that lie on the plane.

**See also**
- [Mesh Symmetry](../../tools/tool_settings.md#^rst-74290481f9ca7bb2) continuously
maintains symmetry while editing the mesh.
- The [Mirror Modifier](../../../modifiers/generate/mirror.md) symmetrizes the mesh
non-destructively.
- The [Mirror](mirror.md) operator simply flips the
mesh without cutting or copying.

## Options

Section anchor. ^rst-af0849c265b22b8f

**Direction**
The axis and direction of the effect, in the object's [Local Space](../../../../glossary/index.md#^rst-7fc1a3e91438d2f2).
For example, *-X to +X* deletes the geometry that's to the right of the
object origin (positive X coordinate) and replaces it by a mirrored copy
of the geometry on the left (negative X coordinate).
**Threshold**
The vertices in this range will be snapped to the plane of symmetry.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_mesh_symmetrize_example-1.png).
> Figure option: :width: 320px
Mesh before Symmetrize.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_mesh_symmetrize_example-2.png).
> Figure option: :width: 320px
Mesh after Symmetrize.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/symmetrize.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/editing/mesh/symmetrize.html)
