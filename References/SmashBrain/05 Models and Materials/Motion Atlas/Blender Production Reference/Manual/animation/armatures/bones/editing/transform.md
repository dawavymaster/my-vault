---
title: "Transform"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: animation/armatures/bones/editing/transform.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/bones/editing/transform.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/bones/editing/transform.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

# Transform

Section anchor. ^rst-aae90450a892c336

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_bones_editing_transform_panel.png).
> Figure option: :align: right
> Figure option: :width: 165px
> Figure option: :figwidth: 165px
The Transform panel for armatures in Edit Mode.

We will not detail here the various transformations of bones, nor things like axis locking, pivot points, and so on,
as they are common to most object editing, and already described in
the [mesh section](../../../../scene_layout/object/editing/transform/control/index.md).
The same goes for mirroring,
as it is nearly the same as with [mesh editing](../../../../modeling/meshes/editing/mesh/mirror.md).
Just keep in mind that bones' roots and tips behave more or less like meshes' vertices,
and bones themselves act like edges in a mesh.

As you know, bones can have two types of relationships: They can be parented,
and in addition connected. Parented bones behave in *Edit Mode* exactly as if they
had no relations. They can be moved, rotated, scaled, etc. without affecting their descendants.
However, connected bones must always have parent's tips connected to child's roots,
so by transforming a bone, you will affect all its connected parent/children/siblings.

While with other transform tools, the "local axes" means the object's axes,
here they are the bone's own axes (when you lock to a local axis,
by pressing the relevant key twice, the constraint is applied along the selected bone's local axis,
not the armature object's axis).

Finally, you can edit in the *Transform* panel in the Sidebar region
the positions and radius of both joints of the active selected bone,
as well as its [roll rotation](bone_roll.md#^rst-1a891509be0775e3).

## Scale Radius

Section anchor. ^rst-a293f8e4b7f920e3

**UI reference**
:Mode:      Edit Mode
:Menu:      **Armature → Transform → Scale Radius**
:Shortcut:  **Alt-S**
You can alter the radius that a bone has by selecting the head, body or tail of a bone,
and then press **Alt-S** and move the mouse left or right.
If the body is selected the mean radius will be scaled.
And as usual, with connected bones, you scale at the same time the radius
of the parent's tip and of the children's roots.

You can also alter the bone radius by selecting the tail or head of the bone you wish to alter,
then navigate to **Properties → Bone → Deform → Radius Section**
and entering new values for the *Tail* and *Head* number fields.

**Table: Bone Scale and Scale Radius comparison. — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_bones_selecting_single-bone.png).
A single selected bone in Octahedron visualization.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_bones_editing_transform_scaling-bone-radius-2.png).
After normal scale.

**Row 2**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_bones_editing_transform_scaling-bone-radius-3.png).
A single selected bone in Envelope visualization.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_bones_editing_transform_scaling-bone-radius-4.png).
After Scaled Radius. Its length remains the same, but its joints' radius are bigger.

Note that, when you resize a bone (either by directly scaling it, or by moving one of its joints),
Blender automatically adjusts the end-radii of its envelope proportionally to the size of the modification.
Therefore, it is advisable to place all the bones first, and only then edit their properties.

## Scale Envelope Distance

Section anchor. ^rst-043dd1dd6436b0f8

**UI reference**
:Mode:      Edit Mode and Pose Mode
:Menu:      **Armature → Transform → Scale Envelope Distance**
:Shortcut:  **Shift-Ctrl-Alt-S**
You can alter the size of the Bone Envelope volume by clicking on the body of the bone you want to alter,
**Shift-Ctrl-Alt-S** then drag your mouse left or right and the Bone Envelope volume will alter accordingly.

You can also alter the Bone Envelope volume by selecting the Bone you wish to alter and
then navigate to **Properties → Bone → Deform → Envelope → Distance**
then enter a new value into it.

Altering the Bone Envelope volume does not alter the size of the bone just the range
within which it can influence vertices of child objects.

**Table: Envelope scaling example. — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_bones_editing_transform_scaling-bone-radius-3.png).
A single bone selected in Envelope visualization.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_bones_editing_transform_scaling-bone-radius-5.png).
Its envelope distance scaled.

**Table: "Bone size" scaling example. — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_bones_editing_transform_scaling-bone-size-1.png).
A single "default size" bone selected in B-Bone visualization.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_bones_editing_transform_scaling-bone-size-2.png).
Its envelope distance scaled.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_bones_editing_transform_scaling-bone-size-3.png).
The same armature in Object Mode and B-Bone visualization, with Bone.004's size scaled up.

Reference anchor: `bpy.ops.armature.align`. ^rst-bf8f06f3c6a38023

## Align to Active Bone or Parent

Section anchor. ^rst-2aa8574605330cb3

**UI reference**
:Mode:      Edit Mode
:Menu:      **Armature → Transform → Align to Active Bone or Parent**
:Shortcut:  **Ctrl-Alt-A**
Rotates the selected bones to achieve the same orientation as the active one.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/bones/editing/transform.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/animation/armatures/bones/editing/transform.html)
