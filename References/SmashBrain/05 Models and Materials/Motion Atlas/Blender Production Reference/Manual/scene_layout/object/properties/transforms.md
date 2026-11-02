---
title: "Transform"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: scene_layout/object/properties/transforms.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/properties/transforms.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/properties/transforms.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Transform

Section anchor. ^rst-aae90450a892c336

**UI reference**
:Mode:      Object Mode
:Panel:     **Properties → Object Properties → Transform**
:Panel:     **3D Viewport → Sidebar → Transform**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/scene-layout_object_properties_transforms_panel.png).
> Figure option: :align: right
Transform Properties.

The *Transform* panel in the Sidebar region allows you to view and
manually/numerically control the position, rotation, and other properties of an object, in *Object Mode*.
Each object stores its position, orientation, and scale values.
These may need to be manipulated numerically, reset, or applied.
In *Edit Mode*. It mainly allows you to enter precise coordinates for a vertex,
or median position for a group of vertices (including an edge/face). As each type of object has a different set of
options in its *Transform* panel in *Edit Mode*,
see their respective descriptions in the [Modeling chapter](../../../modeling/index.md).

Use this panel to either edit or display the object's transform properties such as position,
rotation and/or scaling. These fields change the object's origin and then affect the aspect of
all its *vertices* and faces.

> Source layout/condition: `container lead`. Content below is preserved without Sphinx layout/conditional evaluation.
> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/properties/transforms.rst#L32).

Reference anchor: `bpy.types.Object.location`. ^rst-2c0c5d9f6f19e062

**Location**
The object's origin location in local coordinates.

Reference anchor: `bpy.types.Object.rotation`. ^rst-4cfc302f86bb35d2

**Rotation**
The object's local orientation, relative to the global axes and its own origin.

Reference anchor: `bpy.types.Object.rotation_mode`. ^rst-92466205fa6b7428

**Rotation Mode**
Method for calculating rotations, additional information can be found
in the [manual's appendix](../../../advanced/appendices/rotations.md).

Changing the rotation mode does not convert existing animation. To preserve
animated motion when switching rotation modes, use the
[Convert Rotation Mode](../editing/animation.md#^rst-2659c869c8801eda) operator.

**:Euler:**
The gizmo handles are aligned to the [Euler](../../../glossary/index.md#^rst-494d7d2b51944dab) axis,
allowing you to see the discrete XYZ axis underlying the Euler rotation,
as well as possible [Gimbal Lock](../../../glossary/index.md#^rst-adba3123d0268ca5).
**:Axis Angle:**
The X, Y, and Z coordinates define a point relative to the object origin.
This point and the origin define an axis around the W value defines the rotation.
**:Quaternion:**
X, Y, Z and W correspond to the [Quaternion](../../../glossary/index.md#^rst-84e3bf87d14aad72) components.

Reference anchor: `bpy.types.Object.scale`. ^rst-893b38156acba85c

**Scale**
The object's relative scale along the local axis
(e.g. the *Scale X* value represents the scale along the local X axis).
Each object (cube, sphere, etc.), when created, has a scale of one unit in each local direction.
To make the object bigger or smaller, you scale it in the desired axis.

Reference anchor: `bpy.types.Object.dimensions`. ^rst-40d73b56a023a3b7

**Dimensions**
The size of the object's bounding box
(aligned with the local axes -- think of a cardboard box just big enough to hold the object).

Reference anchor: `bpy.types.Object.lock`. ^rst-3811de7aab3e69f8

**Transform Properties Locking**
When the toggle is locked, the corresponding transformation value
can not be changed in any interactive operation.
But the value can still be changed using non-interactive operations,
like editing the corresponding number field or using Python.

For example, if you locked the *Location X* property
then you cannot use the 3D gizmo to move the object along the global X axis.
But you can still move it using the *Location X* number field.
Consider the locking feature as a rigid constraint only changeable from the panel.

To lock a property, click the padlock icon next to the button.
The button is unlocked if the icon shows an open padlock,
and it is locked if the icon appears as a closed padlock.

Reference anchor: `bpy.types.Object.delta`. ^rst-6428498e7145b6be

## Delta Transforms

Section anchor. ^rst-b745c8e2986674bc

**UI reference**
:Mode:      Object Mode
:Panel:     **Properties → Object Properties → Transform → Delta Transforms**
Delta Transforms are simply transformations that are applied on top of the transforms described above.
Delta Transforms are particularly useful in animations. For example,
you can animate an object with the primary transforms then move them around with Delta Transforms.

## Parent Inverse Transform

Section anchor. ^rst-a08380093b63b6bf

**UI reference**
:Mode:      Object Mode
:Panel:     **Properties → Object Properties → Transform → Parent Inverse**
:Context:   Available when the selected object is parented by another object.
The *Parent Inverse* transform defines how the child object's local space
is offset relative to its parent. It ensures that when parenting is created,
the child keeps its current world position, even though it now inherits
transforms from the parent.

The matrix is displayed decomposed into **Location**, **Rotation**, and **Scale** values.
These represent the offset needed to maintain the child's position relative to its parent.
The values are read-only and shown for inspection only.

The *Rotation Mode* determines how the rotation component is displayed,
and can be switched between systems such as *XYZ Euler*, *Axis Angle*, or *Quaternion*.
This behaves identically to the [bpy.types.Object.rotation_mode](transforms.md#^rst-92466205fa6b7428) selector used in the main transform panel.

### Clear Parent Inverse Transform

Section anchor. ^rst-55009bdeda479fbf

Clears the *Parent Inverse* matrix from the selected objects. With an empty matrix,
the location, rotation, and scale properties of the children are interpreted
directly in the coordinate space of the parent.

This effectively makes the child's transforms relative to the parent's origin,
potentially moving the object in world space.

See [bpy.ops.object.parent_clear](../editing/parent.md#^rst-26d2ac910acc3257) for additional methods to clear or manage parent-child relationships.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/properties/transforms.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/scene_layout/object/properties/transforms.html)
