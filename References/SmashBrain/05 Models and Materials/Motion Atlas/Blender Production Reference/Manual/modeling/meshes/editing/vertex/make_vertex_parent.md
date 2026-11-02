---
title: "Make Vertex Parent"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/editing/vertex/make_vertex_parent.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/vertex/make_vertex_parent.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/vertex/make_vertex_parent.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.ops.object.vertex_parent_set`. ^rst-101ca1d7e14ae7e6

# Make Vertex Parent

Section anchor. ^rst-42b8db88826ab653

**UI reference**
:Mode:      Edit Mode
:Menu:      **Vertex → Make Vertex Parent**
:Shortcut:  **Ctrl-P**
Parents the selected objects to the selected vertex or triplet of vertices.

If one vertex is selected, the objects will start following its location.
If three vertices are selected, the objects will follow the centerpoint of the resulting
triangle and rotate together with that triangle. (No triangular face needs to exist.)

While in Edit Mode, the child objects can be selected by clicking them in the
[Outliner](../../../../editors/outliner/introduction.md) or pressing **Ctrl-LMB** on them
in the 3D Viewport. If Blender switches back to Object Mode at this point, make sure that
**Edit → Lock Object Modes** is enabled in the topbar.

**See also**
- [Parenting overview](../../../../scene_layout/object/editing/parent.md)
- [Hooks](hooks.md) -- for the opposite operation, "parenting" vertices to objects.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/vertex/make_vertex_parent.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/editing/vertex/make_vertex_parent.html)
