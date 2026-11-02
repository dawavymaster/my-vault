---
title: "Bisect"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/editing/mesh/bisect.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/bisect.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/bisect.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.ops.mesh.bisect`. ^rst-7254a450facfb620

Reference anchor: `tool-mesh-bisect`. ^rst-7fac178e8d7f087d

# Bisect

Section anchor. ^rst-88479e3ee58440e3

**UI reference**
:Mode:      Edit Mode
:Tool:      **Toolbar → Knife → Bisect**
:Menu:      **Mesh → Bisect**
The Bisect tool cuts the selected geometry in two using an infinitely large plane.

## Usage

Section anchor. ^rst-c4a2080973376029

Orient the view so that the cutting plane will appear as a line (for example, the Top view
when cutting the mesh into left and right halves). Then activate the tool and drag the cutting
line using **LMB**. While dragging, the following shortcuts are available (also shown in
the [status bar](../../../../interface/window_system/status_bar.md)):

**Move **Spacebar****
Changes the location of the line.
**Snap **Ctrl****
Constrains the rotation of the line to 15 degree intervals.
**Flip **F****
Changes which side of the plane is seen as the "outer" side. This is later used with the
*Fill* and *Clear Inner/Outer* options.

## Options

Section anchor. ^rst-811271f58222e9f6

After dragging the line, a yellow arrow shows the direction towards the "outer" side,
and the following options are available in the [bpy.ops.screen.redo_last](../../../../interface/undo_redo.md#^rst-aef268894086f8e8) panel:

**Plane Point, Plane Normal**
The plane can be numerically adjusted for precise values.
**Fill**
Create new faces along the cutting plane to cover up any holes left by *Clear Inner/Outer*.
Materials, UV coordinates, and Color Attributes are assigned based on the surrounding geometry.
**Clear Inner/Outer**
Delete any geometry on the "inner"/"outer" side of the cutting plane. Note that this also
affects geometry that was not originally selected.
**Axis Threshold**
Any vertices closer to the cutting plane than this threshold will be reused.
For the rest of the mesh, new vertices and edges are created.

## Examples

Section anchor. ^rst-a3a0b808ba035105

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_mesh_bisect_example.png).
> Figure option: :width: 300px
Example of a common use of bisect.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_mesh_bisect_uv.jpg).
> Figure option: :width: 320px
Example of bisect with the *Fill* option enabled.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/bisect.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/editing/mesh/bisect.html)
