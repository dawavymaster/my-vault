---
title: "Skin Resize"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/editing/mesh/transform/skin_resize.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/transform/skin_resize.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/transform/skin_resize.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../../README.md) and [full license](../../../../../../LICENSE.txt).

Reference anchor: `bpy.ops.transform.skin_resize`. ^rst-8e70f5d23c35ff7c

# Skin Resize

Section anchor. ^rst-8c1cc5bb8ff44a23

**UI reference**
:Mode:      Edit Mode
:Menu:      **Mesh → Transform → Skin Resize**
:Shortcut:  **Ctrl-A**
Changes the X and Y skinning radii of the selected vertices for use with the
[Skin Modifier](../../../../modifiers/generate/skin.md). (For meshes that don't have this modifier,
activating this operator does nothing.)

To change only one of the radii, press **X** or **Y** while the operator is active,
or change a *Scale X/Y* property in the [bpy.ops.screen.redo_last](../../../../../interface/undo_redo.md#^rst-aef268894086f8e8) panel.

The radii can also be adjusted in the [modeling-mesh-transform-panel](basic.md#^rst-8bcd431f17e26cc2) in the Sidebar.

**Note**
If the modifier is deleted, the skinning radii will be lost.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_generate_skin_example.png).
Simple creature, made with only the Skin and Subdivision Surface modifiers.

---

[Reference library index](../../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/transform/skin_resize.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/editing/mesh/transform/skin_resize.html)
