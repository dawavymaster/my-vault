---
title: "Push/Pull"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/editing/mesh/transform/push_pull.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/transform/push_pull.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/transform/push_pull.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../../README.md) and [full license](../../../../../../LICENSE.txt).

Reference anchor: `bpy.ops.transform.push_pull`. ^rst-61c3a4d94f98d2bd

Reference anchor: `tool-transform-push_pull`. ^rst-ad44af7dd62e5b0b

# Push/Pull

Section anchor. ^rst-98d6a0005ca95915

**UI reference**
:Mode:      Object and Edit Modes
:Tool:      **Toolbar → Shrink/Fatten → Push/Pull**
:Menu:      **Object/Mesh → Transform → Push/Pull**
Moves the selected elements further away from or closer to the
[Pivot Point](../../../../../editors/3dview/controls/pivot_point/index.md),
all by the same distance.

When using the tool, simply drag the yellow pin.

When using the menu item, move the mouse down to Push or up to Pull
(Alternatively, type a number for the *Distance* option.)
Then press **LMB** or **Return** to confirm,
or **RMB** or **Esc** to cancel.

After confirming, the distance can still be changed in the
[bpy.ops.screen.redo_last](../../../../../interface/undo_redo.md#^rst-aef268894086f8e8) panel.

## Options

Section anchor. ^rst-3fb2139b4d753339

**Distance**
How far to push (negative) or pull (positive) the selected items.
**Mirror Editing**
Whether to also affect matching geometry on the other side of the mesh.
[Mesh Symmetry](../../../tools/tool_settings.md#^rst-74290481f9ca7bb2)
needs to be enabled for this to work.
**Proportional Editing**
See [Proportional Editing](../../../../../editors/3dview/controls/proportional_editing.md).

## Example

Section anchor. ^rst-a782278d52e1b61d

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_mesh_transform_push-pull_vertices.png).
Pushing vertices away from the 3D Cursor (middle) compared to scaling (right).

---

[Reference library index](../../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/transform/push_pull.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/editing/mesh/transform/push_pull.html)
