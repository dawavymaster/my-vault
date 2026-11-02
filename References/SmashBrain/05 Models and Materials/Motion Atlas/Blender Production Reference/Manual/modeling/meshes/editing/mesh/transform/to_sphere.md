---
title: "To Sphere"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/editing/mesh/transform/to_sphere.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/transform/to_sphere.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/transform/to_sphere.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../../README.md) and [full license](../../../../../../LICENSE.txt).

Reference anchor: `bpy.ops.transform.tosphere`. ^rst-d81cd91099d24431

Reference anchor: `tool-transform-to_sphere`. ^rst-55038e3c999f23ac

# To Sphere

Section anchor. ^rst-2dcd161842bb3caf

**UI reference**
:Mode:      Object and Edit Modes
:Menu:      **Mesh → Transform → To Sphere**
:Shortcut:  **Shift-Alt-S**
The *To Sphere* transformation deforms the selected geometry to look more like a sphere.

Reference anchor: `fig-mesh-deform-to-sphere-monkey`. ^rst-ace8bfa3b5e1fd14

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_mesh_transform_to-sphere_suzanne-spherical.png).
Monkey with increasing sphericity (0%, 25%, 50%, 100%).

## Usage

Section anchor. ^rst-6e772e400cba1c25

Click the menu item or press the keyboard shortcut, then move the mouse right or left
(or type a number between 0 and 1) to make the selection more or less spherical.
Finally, press **LMB** or **Return** to confirm, or **RMB** or **Esc** to cancel.

## Options

Section anchor. ^rst-af0849c265b22b8f

**Factor**
A value between 0 and 1 indicating how strongly the selection is spherized.

**Mirror Editing**
Whether to also affect matching geometry on the other side of the mesh.
[Mesh Symmetry](../../../tools/tool_settings.md#^rst-74290481f9ca7bb2)
needs to be enabled for this to work.

**Proportional Editing**
See [Proportional Editing](../../../../../editors/3dview/controls/proportional_editing.md).

## Examples

Section anchor. ^rst-14556482dca140c6

Meshes with higher density will give better results:

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_mesh_transform_to-sphere_cubes-spherical.png).
To Sphere applied to cubes with different subdivision levels.

The results are also different depending on the number and arrangement of the selected elements:

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_mesh_transform_to-sphere_other-spherical.png).
To Sphere applied to different selections.

---

[Reference library index](../../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/transform/to_sphere.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/editing/mesh/transform/to_sphere.html)
