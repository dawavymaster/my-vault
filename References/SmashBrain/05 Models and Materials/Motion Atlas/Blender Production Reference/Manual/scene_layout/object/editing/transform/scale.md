---
title: "Scale"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: scene_layout/object/editing/transform/scale.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/editing/transform/scale.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/editing/transform/scale.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.ops.transform.resize`. ^rst-1512eeeb1a28158c

# Scale

Section anchor. ^rst-3aeaa9b67956977f

**UI reference**
:Mode:      Object and Edit Modes
:Menu:      **Object/Mesh/Curve/Surface → Transform → Scale**
:Shortcut:  **S**
Scaling means changing proportions of objects. Pressing **S** will enter
the *Scale* transformation mode where the selected element is scaled inward or
outward according to the mouse pointer's location. The element's scale will
increase as the mouse pointer is moved away from the Pivot Point and decrease as
the pointer is moved towards it. If the mouse pointer crosses from the original side of
the [Pivot Point](../../../../editors/3dview/controls/pivot_point/index.md)
to the opposite side, the scale will continue in the negative direction and flip the element.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/scene-layout_object_editing_transform_scale_basic-usage.png).
Basic scale usage. From left to right, the panels show: the original object,
a scaled down object, a scaled up object and a scale-flipped object.

The amount of scaling will be displayed in the header of the 3D Viewport.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/scene-layout_object_editing_transform_scale_display-values.png).
Scale values.

**See also**
Using a combination of shortcuts gives you more control over your transformation.
See [Transform Control](control/index.md).

### Options
**Scale X, Y, Z**
The amount to resize the selection on the respective axis.

**Orientation**
Aligns the transformation axes to a specified orientation constraint.
See [Transform Orientations](../../../../editors/3dview/controls/orientation.md) for more information.

**Proportional Editing**
The extruded face will affect nearby geometry.
See [Proportional Editing](../../../../editors/3dview/controls/proportional_editing.md) for a full reference.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/editing/transform/scale.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/scene_layout/object/editing/transform/scale.html)
