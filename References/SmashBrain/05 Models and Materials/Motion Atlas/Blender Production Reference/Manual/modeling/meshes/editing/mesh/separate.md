---
title: "Separate"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/editing/mesh/separate.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/separate.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/separate.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.ops.mesh.separate`. ^rst-f16a6ba0a8b37bd0

Reference anchor: `object-separate`. ^rst-67ce830b3d240299

# Separate

Section anchor. ^rst-13513ae17f138567

**UI reference**
:Mode:      Edit Mode
:Menu:      **Mesh → Separate**
:Shortcut:  **P**
Splits the mesh into two or more new, separate mesh objects.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_mesh_separate_example.png).
Suzanne dissected neatly.

## Options

Section anchor. ^rst-44d340da7e05782a

**Selection**
Disconnects the selected geometry from its surroundings and moves it into a new object.
**By Material**
Splits the mesh into an object per [material slot](../../../../render/materials/assignment.md#^rst-4e7d3faf2c55032c),
each containing the faces using that material slot. This is done for the whole mesh regardless
of the selection.
**By Loose Parts**
Creates an object for every independent (disconnected) piece of the original mesh.
This is done for the whole mesh regardless of the selection.

**See also**
- [bpy.ops.mesh.split](split.md#^rst-9b9bf46d33979328) for disconnecting geometry without moving it into a new object.
- [Join](../../../../scene_layout/object/editing/join.md) for merging multiple objects into one.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/separate.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/editing/mesh/separate.html)
