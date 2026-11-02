---
title: "Shrink/Fatten"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/editing/mesh/transform/shrink-fatten.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/transform/shrink-fatten.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/transform/shrink-fatten.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../../README.md) and [full license](../../../../../../LICENSE.txt).

Reference anchor: `bpy.ops.transform.shrink_fatten`. ^rst-51bfdde8f98dfdd9

Reference anchor: `tool-mesh-shrink-fatten`. ^rst-dc1f4f09513ca7e5

# Shrink/Fatten

Section anchor. ^rst-53bd2b9e402e4a0f

**UI reference**
:Mode:      Edit Mode
:Tool:      **Toolbar → Shrink/Fatten**
:Menu:      **Mesh → Transform → Shrink/Fatten**
:Shortcut:  **Alt-S**
Moves the selected vertices "inwards" or "outwards" along their normal,
all by the same distance.

After clicking the menu item or pressing the keyboard shortcut, move the mouse down to
shrink or up to fatten. (Alternatively, type a distance on the keyboard.) Then
press **LMB** or **Return** to confirm or **RMB** or **Esc** to cancel.

**Table — structured rows**
Table option: :widths: 1 1 1
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_mesh_transform_shrink-fatten_before.png).
Mesh before shrink/fatten.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_mesh_transform_shrink-fatten_inflate-negative.png).
Shrunk using a negative value.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_mesh_transform_shrink-fatten_inflate-positive.png).
Fattened using a positive value.

## Options

Section anchor. ^rst-2eeea708d680af69

These settings can be changed in the [bpy.ops.screen.redo_last](../../../../../interface/undo_redo.md#^rst-aef268894086f8e8) panel.

**Offset**
How far to move each vertex.

**Offset Even**
When disabled, each vertex is offset by the same distance.
When enabled, each *edge* is offset by the same distance.

This option can also be toggled before confirming by pressing **S** or holding **Alt**.
(These shortcuts are shown in the status bar.)

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_face_extrude-faces-normal_offset-even-off.png).
Fattening with Offset Even disabled.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_face_extrude-faces-normal_offset-even-on.png).
Fattening with Offset Even enabled.

**Mirror Editing**
Whether to also affect matching geometry on the other side of the mesh.
[Mesh Symmetry](../../../tools/tool_settings.md#^rst-74290481f9ca7bb2)
needs to be enabled for this to work.

**Proportional Editing**
See [Proportional Editing](../../../../../editors/3dview/controls/proportional_editing.md).

---

[Reference library index](../../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/transform/shrink-fatten.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/editing/mesh/transform/shrink-fatten.html)
