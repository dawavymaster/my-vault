---
title: "Proportional Editing"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/3dview/controls/proportional_editing.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/controls/proportional_editing.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/controls/proportional_editing.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.ToolSettings.use_proportional_edit_objects`. ^rst-d40f63fee74494d3

Reference anchor: `bpy.types.ToolSettings.use_proportional_edit`. ^rst-8d929eb5350607cb

# Proportional Editing

Section anchor. ^rst-810c172dea03b536

**UI reference**
:Mode:      Object and Edit Mode
:Location:  **Header → Proportional Editing**
:Shortcut:  **O**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_3dview_controls_proportional-editing_tool.png).
> Figure option: :align: right
> Figure option: :width: 250px
Proportional Editing popover.

Proportional Editing is a way of transforming selected elements while also affecting
the nearby unselected elements. The farther away an unselected element is, the less it will be affected
(hence the "proportional"). This feature is very useful for smoothly deforming dense meshes.

**Note**
Blender also has a [painting-sculpting-index](../../../sculpt_paint/sculpting/index.md#^rst-26d827aa8e271ae6) workflow
that contains brushes and tools for proportionally editing a mesh without seeing the individual vertices.

## Controls

Section anchor. ^rst-3fa9dd917ec5040b

**Disable **O****
Proportional Editing is off, only selected vertices will be affected.
**Enable **O****
Vertices other than the selected vertex are affected, within a defined radius.

Reference anchor: `bpy.types.ToolSettings.proportional_distance`. ^rst-1e181b55acde5f1c

### Proportional Size

Section anchor. ^rst-39d7b705a5c7d266

You can increase or decrease the radius of the tool's influence during a transform operation
from the Proportional Editing popover or with **WheelUp**/**WheelDown**, or **PageUp**/**PageDown**
respectively. As you change the radius, the points surrounding your selection will adjust their positions
accordingly.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_3dview_controls_proportional-editing_influence.png).
> Figure option: :align: center
Influence circle.

Reference anchor: `bpy.types.ToolSettings.proportional_edit_falloff`. ^rst-337a9439ad3edb6e

### Falloff

Section anchor. ^rst-a229223c2d11ec69

While editing, you can change the curve profile by either clicking the *Falloff* icon in the header
or pressing **Shift-O** to get a pie menu.

**Table — structured rows**
Table option: :widths: 1 1 1
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_3dview_controls_proportional-editing_falloff-constant.png).
Constant, No Falloff.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_3dview_controls_proportional-editing_falloff-random.png).
Random Falloff.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_3dview_controls_proportional-editing_falloff-linear.png).
Linear Falloff.

**Row 2**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_3dview_controls_proportional-editing_falloff-sharp.png).
Sharp Falloff.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_3dview_controls_proportional-editing_falloff-root.png).
Root Falloff.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_3dview_controls_proportional-editing_falloff-sphere.png).
Sphere Falloff.

**Row 3**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_3dview_controls_proportional-editing_falloff-smooth.png).
Smooth Falloff.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_3dview_controls_proportional-editing_falloff-inverse-square.png).
Inverse Square Falloff.

**Column 3:**

## Object Mode

Section anchor. ^rst-f4ed1e2a23382288

Proportional Editing is typically used in *Edit Mode*, but it can also be used in *Object Mode*.
The tool then works on entire objects rather than individual mesh components.

In the image below, the leftmost cylinder is being scaled up vertically,
which also affects the cylinders near it.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_3dview_controls_proportional-editing_object-mode.png).
> Figure option: :width: 50%
> Figure option: :align: center
Proportional Editing in Object Mode.

## Edit Mode

Section anchor. ^rst-eac5f9d1fdaeacd3

When working with dense geometry, it can become difficult to make subtle adjustments
without causing visible lumps and creases in the model's surface.
When you face situations like this, Proportional Editing can help.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_3dview_controls_proportional-editing_mode.png).
> Figure option: :align: center
Proportional Editing in Edit Mode.

### Options

Section anchor. ^rst-a580116957d0a26c

Reference anchor: `bpy.types.ToolSettings.use_proportional_connected`. ^rst-33fbeafb7437afac

**Connected Only **Alt-O****
Rather than using a radius only, the proportional falloff spreads via connected geometry.
This means that you can proportionally edit the vertices in a finger of a hand
without affecting the other fingers. While the other vertices are physically close (in 3D space),
they are far away following the topological edge connections of the mesh.
The icon will have a blue center when *Connected* is active.
This mode is only available in *Edit Mode*.

Reference anchor: `bpy.types.ToolSettings.use_proportional_projected`. ^rst-60c2be2e0b576f64

**Projected from View**
Depth along the view is ignored when applying the radius.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_3dview_controls_proportional-editing_2d-compare.png).
The difference between having "Projected from View" disabled (left) and enabled (right).

## Example

Section anchor. ^rst-65c8a703f8222f96

The image below shows the final render of a low-poly landscape
obtained by moving up the vertices of a triangulated grid
with *Proportional Editing* enabled.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_3dview_controls_proportional-editing_landscape.jpg).
A landscape obtained via Proportional Editing.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/controls/proportional_editing.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/3dview/controls/proportional_editing.html)
