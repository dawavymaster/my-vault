---
title: "Tool Settings"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/tools/tool_settings.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/tools/tool_settings.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/tools/tool_settings.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Tool Settings

Section anchor. ^rst-0232aef2240cd447

## Options

Section anchor. ^rst-3ed6151c8292a2e9

**UI reference**
:Mode:      Edit Mode
:Panel:     **Sidebar → Tool tab → Options panel**
### Transform

Section anchor. ^rst-26c3bafd7155f974

Reference anchor: `bpy.types.ToolSettings.use_transform_correct_face_attributes`. ^rst-7fee5b296dc06362

**Correct Face Attributes**
Adjust geometry attributes like [UVs](../uv/index.md)
and [Color Attributes](../../../sculpt_paint/vertex_paint/index.md) while transforming.

Reference anchor: `bpy.types.ToolSettings.use_transform_correct_keep_connected`. ^rst-52c91baffb426a3c

**Keep Connected**
Merge attributes connected to the same vertex while using *Correct Face Attributes*.

**Tip**
Keeping UVs connected is useful for organic modeling, but not for architectural modeling.

Reference anchor: `bpy.types.Mesh.use_mirror_x`. ^rst-b2fd0820397013c5

Reference anchor: `bpy.types.Mesh.use_mirror_y`. ^rst-9ff94fa44d5e0bac

Reference anchor: `bpy.types.Mesh.use_mirror_z`. ^rst-f6c18d1ba6fc6c7d

Reference anchor: `modeling_meshes_tools-settings_mirror`. ^rst-74290481f9ca7bb2

#### Mirror

Section anchor. ^rst-40e3d8c74831247c

The *Mirror* options enable symmetric transformations
of mesh elements (vertices, edges, or faces) along the selected axis.
When an element is transformed, its exact mirrored counterpart (in local space),
if present, is transformed correspondingly to maintain symmetry.

For the *Mirror* tool to function correctly, mirrored vertices must be precisely aligned with their counterparts.
If vertices are not accurately positioned at their mirror locations,
the *Mirror Axis* will not recognize them as mirrored.
For meshes with visual symmetry but differing topology,
enabling [Topology Mirror](tool_settings.md#^rst-7e87f9a7ee58dfcd) can address this limitation.

**Note**
Strict alignment requirements can make *Mirror* challenging to use.
The [Mirror Modifier](../../modifiers/generate/mirror.md) offers an alternative,
automatically handling symmetry.

Reference anchor: `bpy.types.Mesh.use_mirror_topology`. ^rst-7e87f9a7ee58dfcd

#### Topology Mirror

Section anchor. ^rst-6aff8946a5f92d51

*Topology Mirror* determines mirrored vertices by analyzing their relationships with other vertices in the mesh,
rather than relying solely on vertex positions.
By evaluating the overall topology, this feature allows non-symmetrical vertices to be treated as mirrored.

*Topology Mirror* requires at least one *Mirror Axis* to be enabled.

**Tip**
*Topology Mirror* is most effective with detailed geometry.
Simple meshes, such as cubes or UV spheres, may produce inconsistent results.

### Example
This example demonstrates how to use *Topology Mirror* effectively:

1. Open a new Blender scene. Delete the default cube and add a Monkey object in the 3D Viewport.
1. Press **Tab** to switch to *Edit Mode*.
1. Disable all *Mirror* axes and move one of the Monkey object's vertices slightly.
1. Enable the *X Axis Mirror* option but leave *Topology Mirror* disabled.
    Move the same vertex again. The *X Axis Mirror* will not affect the mirrored vertices, as they are not perfectly
    aligned.
1. Enable *Topology Mirror* and move the same vertex once more.
    The *X Axis Mirror* will now mirror the other vertex, even though they are not perfectly positioned.

Reference anchor: `bpy.types.ToolSettings.use_mesh_automerge`. ^rst-79fa4edb9e405987

#### Auto Merge

Section anchor. ^rst-b79380c4f8f6a3ed

**UI reference**
:Mode:      Edit Mode
:Menu:      **Sidebar → Tool → Options → Auto Merge**
When enabled, as soon as a vertex moves closer to another one
than the *Threshold* setting, they are automatically merged.
This option affects interactive operations only
(tweaks made in the [bpy.ops.screen.redo_last](../../../interface/undo_redo.md#^rst-aef268894086f8e8) panel are considered interactive too).
If the exact spot where a vertex is moved contains more than one vertex,
then the merge will be performed between the moved vertex and one of those.

Reference anchor: `bpy.types.ToolSettings.use_mesh_automerge_and_split`. ^rst-b87ec77edb783f7c

**Split Edges & Faces**
Detects the intersection of each transformed edge, creating a new vertex in place
and sectioning the edge and the face if any.

Reference anchor: `bpy.types.ToolSettings.double_threshold`. ^rst-ae524f6f5ee484cc

**Threshold**
Defines the maximum distance between vertices that are merged.

### UVs

Section anchor. ^rst-dd3ffb1baa01ce2b

Reference anchor: `bpy.types.ToolSettings.use_edge_path_live_unwrap`. ^rst-8a0d248c84e0a6fa

**Live Unwrap**
Automatically recalculates the UV unwrapping every time an edge has its seam property changed.
Note, this is different than the [Live Unwrap](../uv/editing.md#^rst-a19956324574d948)
option in the UV Editor.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/tools/tool_settings.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/tools/tool_settings.html)
