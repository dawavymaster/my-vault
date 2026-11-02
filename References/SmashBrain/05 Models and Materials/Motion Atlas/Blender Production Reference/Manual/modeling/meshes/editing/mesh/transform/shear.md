---
title: "Shear"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/editing/mesh/transform/shear.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/transform/shear.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/transform/shear.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../../README.md) and [full license](../../../../../../LICENSE.txt).

Reference anchor: `bpy.ops.transform.shear`. ^rst-e29e3d3966dd921c

Reference anchor: `tool-transform-shear`. ^rst-5e765aca2d0bfb26

# Shear

Section anchor. ^rst-be9ea4eff8b05195

**UI reference**
:Mode:      Object and Edit Mode
:Tool:      **Toolbar → Shear**
:Menu:      **Object/Mesh/Curve/Surface → Transform → Shear**
:Shortcut:  **Shift-Ctrl-Alt-S**
Shearing deforms the selected geometry by moving the vertices above the
[Pivot Point](../../../../../editors/3dview/controls/pivot_point/index.md) to the left and the vertices below
that point to the right (or vice versa). The higher or lower a vertex is compared to the pivot point,
the further it will be moved. The result is that vertical edges become diagonal while horizontal edges
stay the same.

## Usage

Section anchor. ^rst-684a4c521ac0752b

### Tool

Section anchor. ^rst-a502edf2a6891793

Set up a pivot point and optionally a [transform orientation](../../../../../editors/3dview/controls/orientation.md).
Pick an axis on the gizmo that matches the desired "above"/"below" direction (which determines
how much each vertex should be sheared). Finally, drag the handle that matches the desired
"horizontal" direction (in which the vertices should be moved).

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_mesh_transform_shear_tool.png).
Using the Shear tool.

### Operator

Section anchor. ^rst-10d7c7d76494aada

Set up a pivot point, then either click the menu item or press the keyboard shortcut.
Move the mouse left or right to shear, then click **LMB** to confirm.

By default, the meanings of "above," "below," and "horizontal" are all in the current
viewing plane in the 3D Viewport, but this can be changed in the options.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_mesh_transform_shear_operator.png).
Using the Shear operator with different pivot points.

## Options

Section anchor. ^rst-be12fc369636affc

**Angle**
How much to "rotate" the vertical edges.
**Axis**
The axis that's perpendicular to the shearing plane. For example, if the vertices
should move along the X axis and their distance from the pivot point should be
measured along the Y axis, the *Axis* should be set to Z.
**Axis Ortho**
The axis along which the vertices should move. This must be different from *Axis*.
**Orientation**
The [Transform Orientation](../../../../../editors/3dview/controls/orientation.md) from which
to pick the *Axis* and *Axis Ortho*.
**Mirror Editing**
Whether to also affect matching geometry on the other side of the mesh.
[Mesh Symmetry](../../../tools/tool_settings.md#^rst-74290481f9ca7bb2)
needs to be enabled for this to work.
**Proportional Editing**
See [Proportional Editing](../../../../../editors/3dview/controls/proportional_editing.md).

---

[Reference library index](../../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/transform/shear.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/editing/mesh/transform/shear.html)
