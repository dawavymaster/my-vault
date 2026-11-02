---
title: "Hooks"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/editing/vertex/hooks.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/vertex/hooks.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/vertex/hooks.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.ops.object.hook`. ^rst-32d2c215e2c635e9

# Hooks

Section anchor. ^rst-d2420154560eebe0

This menu works with the [Hook Modifier](../../../modifiers/deform/hooks.md), which "parents" a set of vertices
to an external object. Transforming that object will then also transform those vertices.

The opposite operation -- parenting an external object to a vertex -- can be achieved using
[Make Vertex Parent](make_vertex_parent.md).

Reference anchor: `bpy.ops.object.hook_add_newob`. ^rst-7868c38d99ea48ff

## Hook to New Object

Section anchor. ^rst-66f5481a4050aba7

**UI reference**
:Mode:      Edit Mode
:Menu:      **Vertex → Hooks → Hook to New Object**
:Shortcut:  **Ctrl-H**
Creates an [Empty](../../../empties.md) at the average position of the selected vertices,
then adds a Hook modifier that attaches the vertices to this Empty.

If no vertices are selected, the active
[Vertex Group](../../properties/vertex_groups/introduction.md) is used instead.

Reference anchor: `bpy.ops.object.hook_add_selob`. ^rst-61be4aaefca61811

## Hook to Selected Object

Section anchor. ^rst-73916f4599b91888

**UI reference**
:Mode:      Edit Mode
:Menu:      **Vertex → Hooks → Hook to Selected Object**
:Shortcut:  **Ctrl-H**
Adds a Hook modifier that attaches the selected vertices to the selected object (that is
not the currently active mesh). If no vertices are selected, the active Vertex Group is used instead.

To select another object while in Edit Mode, either click it in the
[Outliner](../../../../editors/outliner/introduction.md) or click it with **Ctrl-LMB** in the 3D Viewport.

## Hook to Selected Object Bone

Section anchor. ^rst-dd683505d8c0081a

**UI reference**
:Mode:      Edit Mode
:Menu:      **Vertex → Hooks → Hook to Selected Object Bone**
:Shortcut:  **Ctrl-H**
Adds a Hook modifier that attaches the selected vertices to the selected bone.
If no vertices are selected, the active Vertex Group is used instead.

To select the bone of another object while in Edit Mode, click it with **Ctrl-LMB**
in the 3D Viewport.

**Tip**
Attaching vertices to a bone is more commonly done using the
[Armature Modifier](../../../modifiers/deform/armature.md).

## Assign to Hook

Section anchor. ^rst-57b91a5a39252024

**UI reference**
:Mode:      Edit Mode
:Menu:      **Vertex → Hooks → Assign to Hook**
:Shortcut:  **Ctrl-H**
Adds the selected vertices to an existing Hook modifier (as chosen from the menu)
and removes the unselected vertices from it.

Vertices can be assigned to multiple hooks at the same time.

Reference anchor: `bpy.ops.object.hook_remove`. ^rst-b6558ef2ad837c59

## Remove Hook

Section anchor. ^rst-cee3b727ebc559e6

**UI reference**
:Mode:      Edit Mode
:Menu:      **Vertex → Hooks → Remove Hook**
:Shortcut:  **Ctrl-H**
Removes a Hook modifier (as chosen from the menu) from the mesh.

## Select Hook

Section anchor. ^rst-50b18e8c0c9b8026

**UI reference**
:Mode:      Edit Mode
:Menu:      **Vertex → Hooks → Select Hook**
:Shortcut:  **Ctrl-H**
Selects the vertices that are assigned to a particular Hook modifier (as chosen from the menu).

## Reset Hook

Section anchor. ^rst-c9baa3966d41d237

**UI reference**
:Mode:      Edit Mode
:Menu:      **Vertex → Hooks → Reset Hook**
:Shortcut:  **Ctrl-H**
Each Hook modifier stores a rest transformation for the "parent" object where the hooked
vertices stay in their original place. Clicking *Reset Hook* updates this rest transformation
to the parent object's current transformation (meaning the vertices will return to their original location).

## Recenter Hook

Section anchor. ^rst-372c71394dc9cb4b

**UI reference**
:Mode:      Edit Mode
:Menu:      **Vertex → Hooks → Recenter Hook**
:Shortcut:  **Ctrl-H**
Sets the center of a particular Hook modifier (as chosen from the menu) to the position of the
[3D Cursor](../../../../editors/3dview/3d_cursor.md). This is the centerpoint for calculating the *Falloff* distance
of the modifier.

The center is shown in the 3D Viewport as a black dot, and is connected to the "parent" object
with a dashed black line.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/vertex/hooks.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/editing/vertex/hooks.html)
