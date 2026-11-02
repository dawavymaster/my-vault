---
title: "Knife Project"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/editing/mesh/knife_project.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/knife_project.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/knife_project.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.ops.mesh.knife_project`. ^rst-2ab38b9b93ad696c

# Knife Project

Section anchor. ^rst-0be38aba2ff13a4e

**UI reference**
:Mode:      Edit Mode
:Menu:      **Mesh → Knife Project**
Projects the outline of one or more "cookie cutter" objects onto the edited object and creates
new edges there.

The cutter objects must be [Curves](../../../curves/introduction.md) or [Non-manifold](../../../../glossary/index.md#^rst-7e4ad345ea173bd9)
meshes (e.g. flat shapes, loose edges).

**Tip**
[Select Non-Manifold](../../selecting/all_by_trait.md#^rst-24c74b9735570b20) will highlight the cutting edges
of mesh objects.

Projection is done along the [viewing direction](../../../../editors/3dview/navigate/align.md).

## Usage

Section anchor. ^rst-85459027633364be

1. Select the object(s) that should receive the cut and switch to *Edit Mode*.
1. Select the object(s) that should perform the cut by clicking them with **Ctrl-LMB** in the
    3D Viewport or the [Outliner](../../../../editors/outliner/introduction.md).
1. Click **Mesh → Knife Project** in the menu.

If Blender switches back to *Object Mode* when selecting the cutting objects,
make sure that **Edit → Lock Object Modes** is checked in the topbar.

## Options

Section anchor. ^rst-e5dd09cc551209c1

**Cut Through**
Projects the cut through the entire mesh, including back faces not currently visible.

## Examples

Section anchor. ^rst-eb49089f4ea6b157

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_mesh_knife-project_text-before.jpg).
> Figure option: :width: 320px
Before projecting from a text object.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_mesh_knife-project_text-after.jpg).
> Figure option: :width: 320px
Resulting knife projection.

**Row 2**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_mesh_knife-project_mesh-before.jpg).
> Figure option: :width: 320px
Before projecting from a mesh object.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_mesh_knife-project_mesh-after.jpg).
> Figure option: :width: 320px
Resulting knife projection (extruded after).

**Row 3**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_mesh_knife-project_curve-before.png).
> Figure option: :width: 320px
Before projecting from a 3D curve object.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_mesh_knife-project_curve-after.jpg).
> Figure option: :width: 320px
Resulting knife projection (extruded after).

## Known Limitations

Section anchor. ^rst-6d0376bbc95898a3

When cutting multiple meshes in Edit Mode at once,
geometry from these meshes does not occlude separate mesh objects behind them.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/knife_project.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/editing/mesh/knife_project.html)
